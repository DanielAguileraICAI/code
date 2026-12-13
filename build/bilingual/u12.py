"""Unit 12, case templates: each template drawn without a company (the framework) and filled with one well-known case, in English (L="en")
or Spanish (L="es"). Cases: Starbucks in China (market entry), Disney and 21st Century Fox (M&A), Ryanair 2013-2015 (profitability),
Apple's services 2016-2020 (growth), Adobe Creative Cloud (business models), Tesla's Model 3 ramp (operations), Dropbox (launch) and
Starbucks 2007-2010 (a plan that is not delivering). Dates, deal values and reported results are public figures, rounded; per-store,
per-region, momentum, option sizes, churn, OEE rates and thresholds are illustrative and the slides say so."""
import re

from svg import Svg as _Svg, C

_NB = re.compile(r"(\d) (M€|M\$|€|\$)")


class Svg(_Svg):
    """svg.Svg whose boxes keep a figure and its unit together (5,4 M€) and add a little side padding: the wrap estimate runs short."""
    def box(self, x, y, w, h, text="", *a, pad=8, **k):
        if k.get("title"):
            k["title"] = _NB.sub("\\1\u00a0\\2", k["title"])
        text = _NB.sub("\\1\u00a0\\2", text) if text else text
        return super().box(x, y, w, h, text, *a, pad=pad + round(w * 0.045) + 1, **k)


def th(L, v):
    """Whole number with thousands: 50,000 in English, 50.000 in Spanish."""
    t = "{:,}".format(int(round(v)))
    return t.replace(",", ".") if L == "es" else t


def dec(L, v, d=1):
    t = "%.*f" % (d, v)
    return (t.replace(".", ",") if L == "es" else t).replace("-", "−")


def usd_bn(L, v, d=1):
    """$71.3bn in English, 71.300 M$ in Spanish."""
    if L == "es":
        return th(L, v * 1000) + " M$"
    return "$" + dec(L, v, d) + "bn"


def usd_m(L, v):
    """$235m in English, 235 M$ in Spanish; a typographic minus."""
    sg = "−" if v < 0 else ""
    return sg + (th(L, abs(v)) + " M$" if L == "es" else "$" + th(L, abs(v)) + "m")


TONE_C = {"grey": "#8a95a8", "light": "#c3ccd9", "blue": C["blue"], "green": C["green"], "orange": C["orange"], "red": C["red"]}

W = {
    "en": dict(
        h_branch="Branch: the question to answer", h_tool="Course tool (section)", h_num="Number to compute",
        h_br="Branch", h_ver="Verdict", dec="Decision", dec_rule="Decision rule",
        # ---------------------------------------------------------------- 12.1 market entry
        entry=dict(
            root="Should X enter market Y, and how?",
            rows=[("Is the market attractive?", "size, growth, the rules of the game", "market sizing (3.6.1), life cycle (6.6.1), PESTEL (3.2.1)",
                   "market € = units × price; growth % a year"),
                  ("Who competes, how will they react?", "rivals, their response, substitutes", "five forces (3.3.1), strategic groups (3.5.1)",
                   "top-3 share; our price against theirs"),
                  ("Can we win there?", "what travels, what we lack, distance", "VRIO (4.3.1), CAGE distance (9.4.1)",
                   "capability gaps; distance on each axis"),
                  ("Does it pay?", "margin, fixed costs, time to profit", "break-even (5.2.1), payback and NPV (5.4.1)",
                   "break-even share = fixed / (unit contribution × units)"),
                  ("Which way in?", "export, license, ally, buy or build", "entry modes (9.3.1), build, ally or buy (7.4.1)",
                   "break-even share per mode; control kept"),
                  ("What could stop it?", "country, barriers, rivals' reaction", "PESTEL (3.2.1), SWOT (4.1.1)", "payback at half the planned share")],
            rule="Enter if the share you can win by year 3 beats the break-even share of a mode you can carry; run a pilot first if the gap is thin.",
            desc="Description: the market-entry template: the question on the left, six branches (market, competition, fit, economics, entry mode, "
                 "risks), each with its course tool and the number to compute, and the decision rule at the bottom."),
        entry_c=dict(
            head="Starbucks in China, from 1999: the evidence",
            rows=[("Market", "a tea-drinking country of over a billion people, a fast-growing urban middle class, and coffee drunk a few cups a year "
                   "per person", "large, growing from a low base", "green"),
                  ("Competition", "almost no coffee chains in 1999; tea houses as the substitute; app-based rivals such as Luckin only from 2017",
                   "open field at entry", "green"),
                  ("Fit", "the brand and the third place travelled as aspiration; tea culture and ownership rules were the big distances",
                   "fits, with adaptation", "orange"),
                  ("Does it pay?", "US-level prices in the richest cities; a store must sell a few hundred drinks a day to cover rent and staff",
                   "yes, big cities first", "green"),
                  ("Entry mode", "licensees and joint ventures by region; the East China joint venture bought out for about $1.3bn in 2017",
                   "partners first, own later", "blue"),
                  ("Risks", "rules on foreign ownership, slow adoption of coffee, rivals copying the format at lower prices", "real: watch rivals",
                   "orange")],
            dec="Enter the big cities through regional partners, adapt the menu and the stores, and buy the partners out once each region has "
                "the volume; KPI: drinks per store per day.",
            desc="Description: the market-entry template filled with Starbucks in China: for each branch the evidence and a verdict, and the "
                 "decision: enter through regional partners and buy them out once each region has the volume."),
        cage=dict(
            cols=[("Cultural", "high", "red", "a tea-drinking country; coffee drunk a few cups a year per person; small homes",
                   "tea-based drinks and local food; larger stores with more seats, for meeting friends and clients"),
                  ("Administrative", "high", "red", "strict rules on foreign-owned retail when it entered in 1999",
                   "licensees and joint ventures with regional partners; full ownership later"),
                  ("Geographic", "medium", "orange", "far from Seattle's roasting and supply; a vast country of separate regional markets",
                   "one partner per region; a roastery in Shanghai (2017) and coffee grown in Yunnan"),
                  ("Economic", "high", "red", "incomes far below American ones in 1999",
                   "a premium, aspirational brand in the richest cities first, at US-level prices")],
            far="What was far", did="What Starbucks did",
            note="Three of the four distances were high, and each got its own answer: distance is a list of adaptations and partners, not a reason to stay out.",
            desc="Description: the four CAGE distances between the US and China for Starbucks in 1999, how large each was, and the adaptation "
                 "or partner Starbucks used to answer it."),
        store=dict(
            steps=[("Contribution per drink", "$4.50 × 60% = **$2.70**"), ("Drinks a year", "$350,000 / $2.70 = **129,600**"),
                   ("Drinks a day", "129,600 / 360 days = **360**"), ("Against a mature store", "360 / 450 = **80%** of its sales")],
            below="below 360 drinks a day the store loses money", profit="profit", be="break-even 360", mature="mature store: 450",
            head="90 drinks of headroom (20%)", axis="drinks a day per store",
            mean="A new store must reach 80% of a mature store's sales to stop losing money. Prime sites raise the fixed costs and the "
                 "break-even with them, which is why Starbucks opened city by city, with partners carrying the rent of the first stores.",
            mean_t="What it means",
            desc="Description: break-even of one Starbucks store in China, illustrative: 4.50 dollars a drink at a 60 percent contribution is "
                 "2.70; 350,000 dollars of fixed costs a year over 2.70 is 129,600 drinks, 360 a day, 80 percent of a mature store's 450."),
        mode=dict(
            t="Starbucks' profit from one region ($m a year)", x="stores in the region", partner="through a partner", own="own stores",
            cross="crossover: 250 stores", lab1300="1,300 stores (East China, 2017)",
            calc_t="The arithmetic (illustrative)",
            calc="Each store sells **$1m** a year.\n\nPartner: Starbucks earns **10%** of store sales and carries no regional costs.\n\n"
                 "Own: **20%** of sales, minus **$25m** a year of regional costs (roasting, logistics, managers).\n\n"
                 "Crossover: 25 / (0.20 − 0.10) = **250 stores**.\n\nAt 1,300 stores: own **$235m** against **$130m**.",
            desc="Description: Starbucks' yearly profit from one Chinese region against its number of stores, illustrative: through a partner "
                 "0.10 million dollars per store; with its own stores 0.20 per store minus 25 million of regional costs; the lines cross at 250 "
                 "stores; at 1,300 stores own stores earn 235 million against 130."),
        # ---------------------------------------------------------------- 12.2 M&A
        ma=dict(
            root="Should X buy Y, and at what price?",
            rows=[("Why buy, not build or ally?", "the goal: content, capabilities, customers", "build, ally or buy (7.4.1), Ansoff (7.1.1)",
                   "time and cost to build it instead"),
                  ("What is it worth on its own?", "the target's market and results", "five forces (3.3.1), BCG/GE (4.5.1), NPV (5.4.1)",
                   "EBITDA × multiple; share price before the bid"),
                  ("Which synergies?", "cost and revenue gains from combining", "value chain overlap (4.2.1), synergies (7.5.1)",
                   "PV = yearly synergy after tax / discount rate"),
                  ("What is the most we can pay?", "walk-away price, premium, funding", "synergy bridge (7.5.1), NPV (5.4.1)",
                   "max = standalone + PV synergies − integration"),
                  ("What could break it?", "regulators, funding, integration, rivals", "7S (10.2.1), Lewin (10.4.1), five forces (3.3.1)",
                   "share of synergies the premium uses")],
            rule="Buy only if the price stays below standalone value + PV of synergies − integration costs, with a plan for who integrates what; "
                 "otherwise walk away.",
            desc="Description: the M&A template: the question on the left, five branches (why buy, standalone value, synergies, walk-away price, "
                 "risks), each with its course tool and number, and the decision rule at the bottom."),
        ma_c=dict(
            head="Disney and 21st Century Fox, 2017–2019: the evidence",
            rows=[("Why buy?", "Disney+ needed a large library, more subscribers and reach abroad by 2019; building them would take decades",
                   "strong rationale", "green"),
                  ("Standalone", "two studios (Avatar, X-Men, The Simpsons), FX, National Geographic, Star India, 30% of Hulu, 39% of Sky",
                   "rich assets", "green"),
                  ("Synergies", "about $2bn a year of cost savings announced; revenue from Fox content on Disney+, control of Hulu, Star India's Hotstar",
                   "large, half uncertain", "orange"),
                  ("Price", "agreed at $52.4bn in shares (2017); after Comcast's $65bn cash bid, $71.3bn in cash and shares (2018)",
                   "premium pushed up", "red"),
                  ("Risks", "22 regional sports networks to sell; debt for the cash half; two studios and their cultures to merge",
                   "real, and costly", "orange")],
            dec="Buy, because nothing else delivered content by 2019; but the price was near the walk-away line, so the value depended on the "
                "streaming (revenue) synergies.",
            desc="Description: the M&A template filled with Disney's purchase of 21st Century Fox: the evidence and a verdict for each branch, "
                 "and the decision: buy, with a price close to the walk-away line."),
        mamodes=dict(
            cols=[("Build", "grey"), ("Ally: license content", "grey"), ("Buy Fox", "blue")],
            rows=[("What it gives", ["new films and series of its own", "rights to other studios' titles", "Fox's studios, FX, Nat Geo, Star India, Hulu stake"]),
                  ("Speed", ["decades to match a library", "fast", "at closing (2019)"]),
                  ("Control", ["full", "low: owners kept titles for their own services", "full"]),
                  ("Cost", ["billions a year, spread over time", "fees every year", "$71.3bn up front"]),
                  ("Verdict", ["too slow for 2019", "a door that was closing", "the only route in time"])],
            vtones=["red", "orange", "green"],
            rule="The rule of 7.4.1: buy when speed and control matter more than cost and a target exists; Disney itself had stopped licensing its films to Netflix.",
            desc="Description: three ways for Disney to fill its streaming service, build, license or buy Fox, compared on what each gives, "
                 "speed, control and cost; only buying was fast enough for a 2019 launch."),
        maprice=dict(
            t="A walk-away price for Fox ($bn)", axis="axis starts at $40bn",
            cols=["first agreed\nprice, 2017", "+ PV of cost\nsynergies", "− integration\n(illustrative)", "= walk-away\nprice", "price\npaid, 2018"],
            gap="$1.1bn\nabove", calc_t="The calculation",
            calc="Start: the first agreed price, **$52.4bn**, as what the assets were worth before the contest.\n\n"
                 "Cost synergies: $2bn × (1 − 21% tax) = $1.58bn a year; at an illustrative 8%: **$19.8bn**.\n\n"
                 "Integration costs (illustrative): **−$2.0bn**.\n\nWalk-away: 52.4 + 19.8 − 2.0 = **$70.2bn**.\n\n"
                 "Paid **$71.3bn**: revenue synergies had to cover the rest.",
            desc="Description: a value bridge for Fox: the first agreed price of 52.4 billion dollars, plus 19.8 of cost synergies at their "
                 "present value, minus 2 of integration costs, gives a walk-away price of 70.2, against 71.3 paid."),
        maafter=dict(
            boxes=[("Regulators: assets sold", "red", "US approval required selling Fox's 22 regional sports networks: sold to Sinclair in 2019 for "
                    "about $10.6bn, below what they had been valued at a year earlier"),
                   ("Funding: debt, eased", "orange", "half the price in cash, partly borrowed; Fox's 39% of Sky went to Comcast for about $15bn in "
                    "cash, which came to Disney with the deal"),
                   ("Integration: the main cost", "red", "two studios merged, with thousands of job cuts; Fox's first films under Disney lost money; "
                    "the Blue Sky animation studio closed in 2021"),
                   ("Customers: the synergy arrived", "green", "Disney+ launched in November 2019 with Fox titles such as The Simpsons and passed "
                    "100 million subscribers in March 2021")],
            verdict="Verdict: the rationale held and Disney+ grew fast, but the price left no margin for the integration problems, so the deal's value rests on streaming.",
            desc="Description: the risks branch checked after closing: regulators forced the sale of the regional sports networks, the cash "
                 "half was eased by the Sky sale, integration cost jobs, films and a studio, and Disney+ passed 100 million subscribers."),
        # ---------------------------------------------------------------- 12.3 profitability
        profit=dict(
            root="Profits are falling: why, and how to fix it?",
            rows=[("Is it us or the industry?", "do rivals' margins fall too?", "benchmarking (4.4.1), five forces (3.3.1), life cycle (6.6.1)",
                   "our margin and share against the closest rival's"),
                  ("Which revenue driver fell?", "customers × frequency × spend", "profit tree (5.1.1)", "change in each driver and its € effect"),
                  ("Which cost driver rose?", "variable per unit, fixed in total", "value chain (4.2.1), cost drivers (6.2.1), DOL (5.3.1)",
                   "cost per unit; DOL = contribution / profit"),
                  ("Which levers fit our strategy?", "levers for a differentiator or a cost leader", "generic strategies (6.1.1), Bowman (6.4.1)",
                   "volume a price cut needs: m / (m − cut) − 1"),
                  ("Can we buy scale?", "merge or acquire to cut costs", "M&A template (12.2.1), synergies (7.5.1)", "cost synergies as % of the profit gap")],
            rule="Act on the node that moved with two or three levers that fit how the company competes, each with its € effect; never cut costs "
                 "to cure a revenue problem.",
            desc="Description: the profitability template: the question on the left, five branches (us or the industry, revenue, costs, levers "
                 "that fit, buying scale), each with its course tool and number, and the decision rule at the bottom."),
        profit_c=dict(
            head="Ryanair, years to March 2014 and 2015: the evidence",
            rows=[("Us or industry?", "easyJet reported record profits in 2013 and 2014 while Ryanair issued two profit warnings in autumn 2013",
                   "us, not the industry", "red"),
                  ("Revenue", "passengers still grew 3%, to 81.7m, but fares were cut to fill seats: profit per passenger fell from €7.2 to €6.4",
                   "the node that moved", "red"),
                  ("Costs", "fuel, the largest cost, stayed high; aircraft, crews and airports are paid per flight, so most costs are fixed",
                   "amplified the fall", "orange"),
                  ("Levers that fit", "a cost leader whose service irritants drove customers away: allocated seats, a second small bag, lower fees, an app",
                   "cheap fixes, cost lead kept", "green"),
                  ("Buy scale?", "its bids for Aer Lingus had been blocked by the European Commission in 2007 and 2013", "closed", "blue")],
            dec="Keep the lowest cost, remove the irritants that cost little and fill the planes at better fares; KPI: load factor and fare. "
                "Result: 88% and €867m in the year to March 2015.",
            desc="Description: the profitability template filled with Ryanair in 2013 to 2015: the evidence and a verdict for each branch, and "
                 "the decision: keep the cost lead and fix the service irritants."),
        pax=dict(
            years=["year to\nMarch 2013", "year to\nMarch 2014", "year to\nMarch 2015"],
            rows=[("Passengers (m)", ["79.3", "81.7", "90.6"], ["+3%", "+11%"]),
                  ("Profit per passenger (€)", ["7.2", "6.4", "9.6"], ["−11%", "+50%"]),
                  ("Profit after tax (€m)", ["569", "523", "867"], ["−8%", "+66%"])],
            ops=["×", "="],
            note="Passengers grew in both years, so the fall of 2014 came from profit per passenger, which Ryanair itself blamed on fares cut to "
                 "fill seats. In 2015 both nodes rose together: more passengers at a better profit each.",
            note_t="The node that moved",
            desc="Description: Ryanair's profit split into passengers times profit per passenger for the years to March 2013, 2014 and 2015: "
                 "79.3, 81.7 and 90.6 million passengers; 7.2, 6.4 and 9.6 euros per passenger; 569, 523 and 867 million euros of profit."),
        levers=dict(
            heads=["Lever (2013–2014)", "Node it moves", "What it cost Ryanair"],
            rows=[("Allocated seating", "customers: families and groups", "nothing; a new fee to choose a seat", "green"),
                  ("A second free small bag", "customers: an end to a daily irritant", "very little", "green"),
                  ("Lower fees for bags and boarding passes", "customers and the price they perceive", "some fee revenue", "orange"),
                  ("A new website and app", "customers: easier booking", "IT spending", "orange"),
                  ("Business Plus fare", "spend per passenger: business travellers", "a new source of revenue", "green"),
                  ("Flights to main airports", "customers: business travellers", "higher airport charges", "orange")],
            out="Year to March 2015: load factor **88%**, passengers **+11%** to 90.6m, profit after tax **+66%** to **€867m**; unit cost still the lowest.",
            desc="Description: the levers of Ryanair's Always Getting Better programme, the node of the profit tree each one moves and what it "
                 "cost, and the result in the year to March 2015."),
        dol=dict(
            groups=[("Year to March 2014", 3, -8), ("Year to March 2015", 11, 66)],
            vol="passengers", prof="profit after tax",
            calc_t="Operating leverage at work",
            calc="DOL ≈ % change in profit / % change in volume = 66 / 11 ≈ **6** (rough: fares and fuel moved too).\n\n"
                 "Why: aircraft, crews and airports are paid per flight, full or not, so each extra passenger is mostly profit.\n\n"
                 "Backwards: with a DOL of 6, 1% fewer passengers at the same fare costs about **6%** of profit.",
            note="The same leverage cut both ways: in 2014 a small fall in fares turned 3% more passengers into 8% less profit (5.3.1).",
            desc="Description: Ryanair's change in passengers and in profit: plus 3 percent passengers and minus 8 percent profit in the year to "
                 "March 2014, plus 11 percent passengers and plus 66 percent profit in the year to March 2015; a degree of operating leverage near 6."),
        # ---------------------------------------------------------------- 12.4 growth
        growth=dict(
            root="How do we grow from €A to €B?",
            rows=[("How big is the growth gap?", "target against where momentum leads", "SMART objectives (2.2.1)", "gap = target − base × (1 + g)ⁿ"),
                  ("Where can we grow?", "same or new products, same or new markets", "Ansoff (7.1.1), market sizing (3.6.1)", "each option: € × probability"),
                  ("Which businesses get the money?", "where position and returns are best", "BCG (4.5.1), McKinsey/GE (4.6.1)",
                   "market growth, relative share, margin"),
                  ("How do we grow?", "organic, alliance or acquisition", "build, ally or buy (7.4.1), entry modes (9.3.1)", "cost, time to revenue, control"),
                  ("Can we do it?", "capabilities, parenting fit, funding", "VRIO (4.3.1), parenting (7.3.1), NPV (5.4.1)", "capex and NPV per option")],
            rule="Add risk-weighted options, safest first, until they cover the gap; enter diversification only with a capability link, and keep "
                 "a plan B for the largest option.",
            desc="Description: the growth template: the question on the left, five branches (the gap, where to grow, which businesses, how, "
                 "feasibility), each with its course tool and number, and the decision rule at the bottom."),
        growth_c=dict(
            head="Apple's services, fiscal 2016 to 2020: the evidence",
            rows=[("Growth gap", "goal: double $24.3bn by fiscal 2020, 19% a year; momentum alone, at an illustrative 10%, reaches $35.6bn",
                   "about $13bn to fill", "orange"),
                  ("Where", "more to its own users (iCloud, Music, AppleCare), new services (Arcade, TV+, News+, Card), other makers' devices",
                   "three Ansoff boxes", "green"),
                  ("Which business", "services earned a gross margin of about two-thirds, double that of its hardware, while iPhone sales stalled",
                   "invest", "green"),
                  ("How", "mostly built in-house; bought Beats (2014) for Apple Music; allied with Goldman Sachs for the Card",
                   "build, buy and ally", "blue"),
                  ("Can we do it?", "about 1.5 billion active devices by 2020, each with an account and a payment method", "yes: the base", "green")],
            dec="Close the gap from the installed base first and with new services second; KPI: paid subscriptions and services revenue. "
                "Result: $53.8bn in fiscal 2020.",
            desc="Description: the growth template filled with Apple's services from 2016 to 2020: the evidence and a verdict for each branch, "
                 "and the decision: grow from the installed base, then new services."),
        gap=dict(
            t="Apple's services revenue ($bn), fiscal 2016 to the 2020 goal",
            cols=[("fiscal\n2016", 0, 24.3, "grey", "24.3"), ("momentum\n10% a year", 24.3, 35.6, "light", "+11.3"),
                  ("more to\nown users", 35.6, 41.0, "blue", "+5.4"), ("new\nservices", 41.0, 45.8, "blue", "+4.8"),
                  ("other devices,\ncountries", 45.8, 48.6, "orange", "+2.8"), ("goal,\nfiscal 2020", 0, 48.6, "green", "48.6")],
            goal="goal $48.6bn", actual="actual, fiscal 2020: $53.8bn", gapl="gap\n$13.0bn",
            calc="Goal: 2 × 24.3 = **$48.6bn**, 19% a year. Momentum at an illustrative 10%: 24.3 × 1.1⁴ = $35.6bn; gap **$13.0bn**. "
                 "Options weighted (illustrative): 5.4 + 4.8 + 2.8 = **$13.0bn**. Reported result: **$53.8bn**.",
            desc="Description: a waterfall from Apple's services revenue of 24.3 billion dollars in fiscal 2016: momentum adds 11.3, more to its "
                 "own users 5.4, new services 4.8, other devices and countries 2.8, reaching the 48.6 goal; the reported result was 53.8."),
        ansoff=dict(
            cells=[["Apple Music on Android, the TV app on other TVs, new countries: $4bn × 70% = **$2.8bn**", "not needed for this gap; the riskiest box"],
                   ["more iCloud, Music, AppleCare and App Store to 1.5bn devices: $6bn × 90% = **$5.4bn**",
                    "Arcade, TV+, News+, Card, Apple One: $8bn × 60% = **$4.8bn**"]],
            titles=[["Market development", "Diversification"], ["Penetration", "Product development"]],
            xt=["current services", "new services"], yt=["new\nusers", "current\nusers"],
            calc_t="Sized and weighted",
            calc="Each cell: $ if it works × probability (illustrative).\n\nSum: 5.4 + 4.8 + 2.8 = **$13.0bn**, the gap.\n\n"
                 "Penetration carries **42%**: the installed base is the capability that makes it likely (VRIO).\n\n"
                 "Reported result: **$53.8bn**, $5.2bn above the goal.",
            desc="Description: the Ansoff matrix filled with Apple's services options, each sized and weighted: penetration 5.4 billion dollars, "
                 "product development 4.8, market development 2.8, diversification empty; together 13.0, the gap."),
        gmodes=dict(
            heads=["Service", "Mode", "Why that mode"],
            rows=[("Apple Music (2015)", "Buy: Beats, 2014, about $3bn", "a service, a team and music-industry ties, fast", "orange"),
                  ("Apple TV+ (2019)", "Build: its own original series", "control of a brand-new line", "blue"),
                  ("Apple Card (2019)", "Ally: Goldman Sachs, Mastercard", "a bank's licence and balance sheet Apple lacked", "green"),
                  ("Apple Arcade (2019)", "Ally: games paid for by Apple, made by outside studios", "games it could not make itself", "green"),
                  ("iCloud, App Store, AppleCare", "Build", "its own platforms, tied to its devices", "blue")],
            rule="The rule of 7.4.1: buy what you need fast, ally for what you cannot do alone, build what you must control.",
            desc="Description: Apple's new services and the mode each came by: Apple Music through the purchase of Beats, Apple TV+ and "
                 "iCloud built in-house, the Apple Card and Apple Arcade through partners."),
        # ---------------------------------------------------------------- 12.5 business models
        bm=dict(
            root="Model A or model B?",
            rows=[("How does each make money?", "who pays, for what, how often", "Canvas (2.6.1), DBM grid (8.1.1)", "revenue per customer per year"),
                  ("What does each cost?", "acquisition, cost to serve, platform", "unit economics (5.5.1), DOL (5.3.1)",
                   "CAC; contribution per customer; fixed costs"),
                  ("What is a customer worth?", "how long customers stay and pay", "unit economics (5.5.1)", "LTV = yearly contribution / churn; LTV/CAC"),
                  ("How big must it get, how risky?", "break-even base, transition dip, rivals", "break-even (5.2.1), platforms (8.2.1)",
                   "break-even customers = fixed / contribution"),
                  ("Which fits how we compete?", "strategy, resources, switching costs", "generic strategies (6.1.1), VRIO (4.3.1)",
                   "capabilities to build, and their cost")],
            rule="Choose the model with the better LTV/CAC that the company can fund through the transition, after stressing churn, its key assumption.",
            desc="Description: the business-model template: the question on the left, five branches (revenue, cost, lifetime value, scale and "
                 "risk, fit), each with its course tool and number, and the decision rule at the bottom."),
        bm_c=dict(
            head="Adobe: Creative Suite (A) or Creative Cloud (B), 2013: the evidence",
            rows=[("How each earns", "A: up to about $2,600 once, plus paid upgrades many skipped; B: about $50 a month while the user stays",
                   "B, per customer", "green"),
                  ("What each costs", "an extra copy costs almost nothing in both; B adds cloud services but cuts piracy and the entry price",
                   "similar", "blue"),
                  ("Customer worth", "B is worth more if users stay: designers' files and skills are tied to Adobe's tools, so few leave",
                   "B, if churn stays low", "green"),
                  ("Scale and risk", "revenue fell 8% in fiscal 2013 as income arrived month by month; users protested with an online petition",
                   "a dip to fund", "orange"),
                  ("Fit", "the professional standard, used every working day: the profile that suits a subscription", "fits", "green")],
            dec="Switch to subscription only and fund the dip; KPI: subscribers and churn. Revenue rose from $4.06bn (fiscal 2013) to $7.3bn (2017).",
            desc="Description: the business-model template filled with Adobe's move from Creative Suite licences to Creative Cloud: the "
                 "evidence and a verdict for each branch, and the decision: subscription only."),
        ltv=dict(
            t="Lifetime value per customer ($, illustrative)", lic="licence (A)", sub="subscription (B)",
            groups=[("churn 10%: users\nstay 10 years", 3420, 5400), ("churn 20%: users\nstay 5 years", 2880, 2700)],
            calc_t="The calculation",
            calc="**A**: $2,600 once + an upgrade at $600 every 2 years, taken by half: 10 years = $3,800; 5 years = $3,200. × 90% margin: "
                 "**$3,420** and **$2,880**.\n\n**B**: $50 × 12 = $600 a year × 90% = $540; LTV = 540 / churn: **$5,400** at 10%, **$2,700** at 20%.\n\n"
                 "At low churn B is worth **1.6×** A; at double the churn, less.",
            desc="Description: lifetime value of one customer, illustrative: at 10 percent churn the licence buyer is worth 3,420 dollars and "
                 "the subscriber 5,400; at 20 percent churn 2,880 and 2,700."),
        dip=dict(
            l_t="One customer: revenue to date ($, illustrative)", r_t="Adobe's revenue ($bn, fiscal years)",
            lic="licence: $2,600 on day one", sub="subscription: $600 a year", yr="years",
            years=["2011", "2012", "2013", "2014", "2015", "2016", "2017"], vals=[4.22, 4.40, 4.06, 4.15, 4.80, 5.85, 7.30],
            down="−8%", up="+80% in four years",
            note="A customer who would have paid $2,600 at once now pays $600 a year: the company's revenue dips while the base switches, then grows.",
            desc="Description: left, revenue to date from one customer, illustrative: the licence pays 2,600 dollars on day one, the "
                 "subscription 600 a year; right, Adobe's revenue in billions: 4.22, 4.40, 4.06, 4.15, 4.80, 5.85 and 7.30 from 2011 to 2017."),
        # ---------------------------------------------------------------- 12.6 operations
        ops=dict(
            root="How do we cut costs or serve better?",
            rows=[("How much demand must we serve?", "orders, peaks, backlog", "profit tree (5.1.1), market sizing (3.6.1)", "units per period; peak against average"),
                  ("Can we buy better?", "suppliers: how many, how powerful", "supplier power (3.3.1), make or buy (7.2.1)", "share of cost of sales per input"),
                  ("Where does production lose capacity?", "stops, slow cycles, scrap", "value chain (4.2.1), cost drivers (6.2.1)",
                   "OEE = availability × performance × quality"),
                  ("How do goods reach the customer?", "storage, transport, last mile", "transaction costs (7.2.1), value chain (4.2.1)",
                   "cost per delivery; stock days; damage %"),
                  ("Is service good enough?", "lead time, defects, claims", "BSC process KPIs (10.7.1)", "lead time; fill rate; claims per 100")],
            rule="Relieve the bottleneck and raise the OEE before buying capacity; invest only when hidden capacity cannot close the gap, and test the NPV.",
            desc="Description: the operations template: the question on the left, five branches following the flow (demand, supply, production, "
                 "distribution, service), each with its course tool and number, and the decision rule at the bottom."),
        ops_c=dict(
            head="Tesla's Model 3, 2017–2018: the evidence",
            rows=[("Demand", "about 325,000 reservations in the first week; 5,000 cars a week promised by the end of 2017", "far above output", "blue"),
                  ("Supply", "battery modules from the Nevada Gigafactory, where an automated line was slow at first", "an early bottleneck", "orange"),
                  ("Production", "Fremont's final assembly relied on robots that stopped and ran slowly; lines halted in early 2018 to fix them",
                   "the main bottleneck", "red"),
                  ("Distribution", "as output rose in 2018, delivering thousands of cars a week strained Tesla's own delivery network",
                   "the next bottleneck", "orange"),
                  ("Service", "buyers waited months longer than promised: 2,425 cars were built in the last quarter of 2017", "below promise", "red")],
            dec="Raise the OEE of the lines it had (less automation, fix the stations that stop), then add capacity the fastest way, a line in a "
                "tent: about 5,000 a week by end-June 2018.",
            desc="Description: the operations template filled with Tesla's Model 3 ramp: the evidence and a verdict for each stage, and the "
                 "decision: fix the existing lines first, then add a line in a tent."),
        oee=dict(
            rows=[("Rated capacity", 5000, None, "100%"), ("Availability 75%", 3750, "−1,250: stops and halts", "75%"),
                  ("Performance 70%", 2625, "−1,125: slow robot cycles", "52.5%"), ("Quality 80%", 2100, "−525: rework", "42%")],
            unit="cars a week",
            out="OEE = 0.75 × 0.70 × 0.80 = **42%**: about 2,100 good cars a week. Performance to 90% alone: 0.75 × 0.90 × 0.80 = 54%, "
                "**2,700**, with no new line.",
            desc="Description: an illustrative OEE cascade for the Model 3 line in spring 2018: 5,000 cars a week of rated capacity, 3,750 after "
                 "stops, 2,625 after slow cycles, 2,100 good cars after rework: an OEE of 42 percent."),
        ramp=dict(
            t="Model 3 cars built per quarter (reported)",
            q=["Q3\n2017", "Q4\n2017", "Q1\n2018", "Q2\n2018", "Q3\n2018"], v=[260, 2425, 9766, 28578, 53239],
            ev1="lines halted to\nfix automation", ev2="tent line,\nJune 2018",
            calc_t="Hidden capacity, then new (illustrative)",
            calc="Before: two lines rated 5,000 a week at OEE **42%**: 2,100.\n\nFixed: less automation, fewer stops: OEE **65%**: 3,250.\n\n"
                 "Tent line rated 2,500 at 70%: **1,750**.\n\nTotal **5,000 a week**, reached in the last week of June 2018.",
            desc="Description: Model 3 production per quarter as reported, 260, 2,425, 9,766, 28,578 and 53,239 cars from the third quarter of 2017 "
                 "to the third of 2018, with the halts to fix automation and the tent line; an illustrative OEE before and after."),
        # ---------------------------------------------------------------- 12.7 launch
        launch=dict(
            root="Should we launch X, and how?",
            rows=[("Who has the problem?", "the pain, today's fix, willingness to pay", "Lean Canvas (2.6.1)", "% of interviews with the problem; WTP"),
                  ("Is the market big enough?", "TAM, SAM, SOM", "market sizing (3.6.1)", "SOM in € by year 3"),
                  ("Why would customers pick us?", "the edge against substitutes", "ERRC (6.5.1), generic strategies (6.1.1)", "price against substitutes; € saved"),
                  ("Do the unit economics work?", "CAC, LTV, break-even, cash", "unit economics (5.5.1), break-even (5.2.1)", "break-even customers; months of runway"),
                  ("How do we reach first customers?", "first segment, channel, partners", "Canvas channels (2.6.1)", "CAC per channel"),
                  ("How do we test it cheaply?", "the riskiest assumption first", "Lean Startup (2.5.1)", "MVP metric against a set threshold")],
            rule="Launch at scale only when the SOM clears the break-even customers and the MVP clears a threshold fixed before the test: persevere, "
                 "iterate or pivot.",
            desc="Description: the launch template: the question on the left, six branches (problem, market size, edge, unit economics, first "
                 "customers, test), each with its course tool and number, and the decision rule at the bottom."),
        launch_c=dict(
            head="Dropbox, 2007–2010: the evidence",
            rows=[("Problem", "people moved files by e-mailing them to themselves or on USB sticks; existing tools were clumsy", "real and common", "green"),
                  ("Market", "anyone with more than one computer; by 2018 over 500 million registered users, about 11 million of them paying",
                   "huge, few payers", "orange"),
                  ("Edge", "one folder that simply works on every computer, against setups, uploads and backups", "simplicity", "green"),
                  ("Unit economics", "freemium: free users cost storage; paid search cost $233–388 to win a payer of a $99-a-year product",
                   "ads unviable", "red"),
                  ("First customers", "a demo video for early adopters, then a referral programme giving free space to both sides", "referrals", "green"),
                  ("Test", "the video before the product: the beta waiting list went from about 5,000 to 75,000 overnight", "persevere", "green")],
            dec="Launch freemium and grow through referrals, not ads; KPI: sign-ups and the share who pay. Users went from about 100,000 (2008) "
                "to around 4 million (early 2010).",
            desc="Description: the launch template filled with Dropbox: the evidence and a verdict for each branch, and the decision: launch "
                 "freemium and grow through referrals."),
        mvp=dict(
            boxes=[("The riskiest assumption", "that people want sync badly enough to sign up for a product they have never tried"),
                   ("The MVP", "a three-minute video of the prototype syncing files, posted for early adopters"),
                   ("Thresholds, set before (illustrative)", "list doubles in a week: persevere\ngrows, but less: iterate the message\nno rise: pivot")],
            loop=[("Build", "the video, not the product for every system"), ("Measure", "sign-ups to the beta waiting list"),
                  ("Learn", "about 5,000 → 75,000 overnight: persevere")],
            next="next loop:\nthe product",
            note="The test cost days of work; being wrong without it would have cost years of engineering.",
            desc="Description: Dropbox's first build, measure, learn loop: the riskiest assumption, the video MVP, thresholds fixed before the "
                 "test, and the result: the waiting list grew from about 5,000 to 75,000 overnight."),
        cac=dict(
            t="What it cost to win one paying customer, against what one pays ($)",
            rows=[("Paid search: CAC", 233, 388, "red"), ("Price of the product, a year", 99, None, "blue"),
                  ("Referral: free space for both", 5, None, "green")],
            rng="$233–388", ill="a few dollars (illustrative)",
            calc="Search: 233 / 99 = **2.4** to 388 / 99 = **3.9 years** of revenue to repay one customer, before any cost: unviable.\n\n"
                 "Referrals: free space for the user and the friend. Sign-ups rose **60%** and stayed there (founder's figures).",
            desc="Description: Dropbox's cost to win one paying customer through paid search, 233 to 388 dollars, against a price of 99 dollars "
                 "a year, and the referral programme, whose cost was a little free storage."),
        som=dict(
            outer="Registered users: over 500 million (2018)", mid="Paying users: about 11 million, 2.2%",
            inner="Revenue 2017:\n11m × $112 a year ≈ **$1.1bn**",
            calc_t="Plan on the payers",
            calc="The TAM looked like everyone with a computer; the revenue came from about **2%** of users.\n\n"
                 "11 / 500 = **2.2%** free-to-paid conversion.\n\nEach payer covers the storage of about **45** free users.\n\n"
                 "Break-even customers = fixed costs / contribution **per payer**.",
            desc="Description: Dropbox's funnel at its 2018 listing: over 500 million registered users, about 11 million paying, 2.2 percent, "
                 "at about 112 dollars a year, 1.1 billion of revenue in 2017."),
        # ---------------------------------------------------------------- 12.8 turnaround
        turn=dict(
            root="The plan is not delivering: why, and what now?",
            rows=[("Where is the gap?", "actual against plan, unit by unit", "reading the exhibits (1.4.1)", "attainment = actual / plan; margin by unit"),
                  ("Wrong strategy?", "does it still fit the market?", "matrix (10.1.1), five forces (3.3.1)", "price and share against rivals; demand"),
                  ("Wrong execution?", "structure, systems, people, style", "7S (10.2.1), structure (10.3.1)", "lead time, turnover, claims, delays"),
                  ("What do we fix?", "strategy, organisation, mode, or exit", "Lewin (10.4.1), entry modes (9.3.1), exit (7.6.1)",
                   "cost of exit against cost of staying"),
                  ("How will the board know?", "KPIs, targets, a kill rule", "control systems (10.6.1), BSC (10.7.1)", "5 to 8 KPIs with targets and dates")],
            rule="Separate strategy from execution before deciding: change what does not fit, repair what is badly run, exit what cannot be saved, "
                 "and tie each decision to a KPI.",
            desc="Description: the turnaround template: the question on the left, five branches (the gap, wrong strategy, wrong execution, the "
                 "fix, control), each with its course tool and number, and the decision rule at the bottom."),
        turn_c=dict(
            head="Starbucks, 2007–2010: the evidence",
            rows=[("Gap", "US store traffic fell from late 2007; net earnings fell 53% in fiscal 2008; many of the weakest stores were the newest",
                   "the US, newest stores", "red"),
                  ("Strategy", "differentiation through the experience still fitted the market; the goal of 40,000 stores outran it",
                   "the plan, not the position", "orange"),
                  ("Execution", "automatic machines, flavour-locked bags, fast hiring and short training: the experience diluted", "the main cause", "red"),
                  ("Fix", "slower openings, 600 US stores and most Australian ones closed, baristas retrained, coffee ground in store again",
                   "repair and exit", "green"),
                  ("Control", "traffic and comparable sales as the leading signs; record net earnings of $946m in fiscal 2010", "it worked", "green")],
            dec="Keep the strategy, cut the plan back, repair the execution store by store and close the units that cannot be saved; KPI: US store traffic.",
            desc="Description: the turnaround template filled with Starbucks in 2007 to 2010: the evidence and a verdict for each branch, and "
                 "the decision: keep the strategy, cut the plan, repair the execution."),
        tgap=dict(
            t="Net earnings ($m) and stores, fiscal years", yrs=["2006", "2007", "2008", "2009", "2010"], vals=[564, 673, 316, 391, 946],
            stores=["12.4k", "15.0k", "16.7k", "16.6k", "16.9k"], st_l="stores:",
            ev1="Schultz back,\nJan 2008", ev2="600 US closures\nannounced, Jul 2008",
            box_t="The gap, located",
            box="From 2006 to 2008 stores grew by about **a third** and earnings fell **44%**: each store earned less.\n\n"
                "About **70%** of the 600 US stores closed in 2008 had opened since 2006: the gap was in the newest stores.\n\n"
                "Net earnings −53% in fiscal 2008, then a record **$946m** in 2010.",
            desc="Description: Starbucks' net earnings in millions of dollars, 564, 673, 316, 391 and 946 from fiscal 2006 to 2010, with the "
                 "store count rising from about 12,400 to 16,900, and the return of Schultz and the 600 closures marked."),
        s7=dict(
            boxes=[("Strategy", "red", "the goal of 40,000 stores put growth ahead of the experience"),
                   ("Structure", "grey", "no evidence it was the cause"),
                   ("Systems", "red", "automatic espresso machines; flavour-locked bags; speed and opening targets"),
                   ("Shared values", "red", "the craft of coffee and the third place, diluted (Schultz's memo, 2007)"),
                   ("Style", "orange", "management attention on openings and growth"),
                   ("Staff", "orange", "thousands of new baristas hired fast for new stores"),
                   ("Skills", "red", "espresso craft lost: 7,100 stores closed for an afternoon to retrain")],
            leg=[("red", "weak link"), ("orange", "strained"), ("grey", "not the cause")],
            verdict="A sound strategy executed badly, the trouble quadrant of 10.1.1, with a plan that stretched the organisation: repair the "
                    "execution, cut the plan, keep the position.",
            desc="Description: the 7S applied to Starbucks in 2007: strategy, systems, shared values and skills as weak links, style and staff "
                 "strained, structure not the cause; a sound strategy executed badly."),
        tfix=dict(
            heads=["Cause", "Decision (2008)", "KPI to watch"],
            rows=[("Over-stretched plan", "slow US openings; close 600 US stores and most Australian ones", "profit per store; new-store returns"),
                  ("Experience diluted", "Pike Place Roast, ground in store; lower espresso machines, the barista in view", "US store traffic"),
                  ("Skills", "7,100 stores closed for an afternoon of training; 10,000 store managers at a conference in New Orleans",
                   "customer experience scores"),
                  ("Customers drifting away", "loyalty card rewards; My Starbucks Idea for suggestions", "comparable sales"),
                  ("Costs", "jobs cut outside the stores; supply-chain savings", "operating margin")],
            out="Fiscal 2010: record net earnings of **$946m**, after $316m in 2008.",
            desc="Description: Starbucks' decisions of 2008 sorted by the cause they treat, with the indicator that tracks each, and the result: "
                 "record net earnings in fiscal 2010."),
    ),
}

# ---------------------------------------------------------------------------------------------------------------- Spanish
W["es"] = dict(
    h_branch="Rama: la pregunta que responder", h_tool="Herramienta (apartado)", h_num="Cifra que calcular",
    h_br="Rama", h_ver="Veredicto", dec="Decisión", dec_rule="Regla de decisión",
    entry=dict(
        root="¿Debe X entrar en el mercado Y, y cómo?",
        rows=[("¿Es atractivo el mercado?", "tamaño, crecimiento, reglas del juego", "tamaño de mercado (3.6.1), ciclo de vida (6.6.1), PESTEL (3.2.1)",
               "mercado € = unidades × precio; crecimiento % anual"),
              ("¿Quién compite y cómo responde?", "rivales, su respuesta, sustitutivos", "cinco fuerzas (3.3.1), grupos estratégicos (3.5.1)",
               "cuota de los 3 primeros; nuestro precio frente al suyo"),
              ("¿Podemos ganar allí?", "qué viaja, qué nos falta, a qué distancia", "VRIO (4.3.1), distancia CAGE (9.4.1)",
               "carencias de capacidades; distancia en cada eje"),
              ("¿Compensa?", "margen, costes fijos y plazo", "punto muerto (5.2.1), plazo de recuperación y VAN (5.4.1)",
               "cuota de equilibrio = fijos / (contribución × unidades)"),
              ("¿Cómo entrar?", "exportar, licenciar, aliarse o invertir", "modos de entrada (9.3.1), crear, aliarse o comprar (7.4.1)",
               "cuota de equilibrio por modo; control que se conserva"),
              ("¿Qué podría frenarlo?", "país, barreras, reacción de los rivales", "PESTEL (3.2.1), DAFO (4.1.1)", "recuperación con la mitad de la cuota prevista")],
        rule="Entra si la cuota que puedes ganar en el año 3 supera la cuota de equilibrio de un modo que puedas sostener; si el margen es "
             "estrecho, empieza con un piloto.",
        desc="Descripción: la plantilla de entrada en un mercado: la pregunta a la izquierda, seis ramas (mercado, competencia, encaje, "
             "economía, modo de entrada, riesgos), cada una con su herramienta y la cifra que calcular, y la regla de decisión abajo."),
    entry_c=dict(
        head="Starbucks en China, desde 1999: los datos",
        rows=[("Mercado", "un país de té con más de mil millones de habitantes, una clase media urbana que crece deprisa y unas pocas tazas de "
               "café al año por persona", "grande, crece desde muy abajo", "green"),
              ("Competencia", "casi ninguna cadena de café en 1999; las casas de té como sustitutivo; rivales de app como Luckin solo desde 2017",
               "campo libre al entrar", "green"),
              ("Encaje", "la marca y el tercer lugar viajaron como aspiración; la cultura del té y las normas de propiedad eran las grandes distancias",
               "encaja, adaptando", "orange"),
              ("¿Compensa?", "precios como en EE. UU. en las ciudades más ricas; una tienda debe vender unos cientos de bebidas al día para "
               "cubrir local y plantilla", "sí, primero grandes ciudades", "green"),
              ("Modo de entrada", "licenciatarios y empresas mixtas por región; compra de la mitad del socio en el este de China por unos "
               "1.300 M$ en 2017", "socios primero, propio después", "blue"),
              ("Riesgos", "normas sobre propiedad extranjera, adopción lenta del café, rivales que copian el formato más barato", "reales: vigilar a los rivales",
               "orange")],
        dec="Entrar en las grandes ciudades con socios regionales, adaptar la carta y las tiendas, y comprar a los socios cuando cada región tenga "
            "volumen; KPI: bebidas por tienda y día.",
        desc="Descripción: la plantilla de entrada aplicada a Starbucks en China: para cada rama, los datos y un veredicto, y la decisión: "
             "entrar con socios regionales y comprarlos cuando cada región tenga volumen."),
    cage=dict(
        cols=[("Cultural", "alta", "red", "un país de té; unas pocas tazas de café al año por persona; viviendas pequeñas",
               "bebidas con té y comida local; tiendas más grandes, con más asientos, para quedar con amigos y clientes"),
              ("Administrativa", "alta", "red", "normas estrictas sobre el comercio de propiedad extranjera cuando entró, en 1999",
               "licenciatarios y empresas mixtas con socios regionales; propiedad total más tarde"),
              ("Geográfica", "media", "orange", "lejos del tueste y el suministro de Seattle; un país enorme de mercados regionales separados",
               "un socio por región; una tostaduría en Shanghái (2017) y café cultivado en Yunnan"),
              ("Económica", "alta", "red", "rentas muy por debajo de las de EE. UU. en 1999",
               "una marca prémium y aspiracional, primero en las ciudades más ricas, a precios como en EE. UU.")],
        far="Qué quedaba lejos", did="Qué hizo Starbucks",
        note="Tres de las cuatro distancias eran altas y cada una tuvo su respuesta: la distancia es una lista de adaptaciones y socios, no un motivo para quedarse fuera.",
        desc="Descripción: las cuatro distancias CAGE entre EE. UU. y China para Starbucks en 1999, su tamaño y la adaptación o el socio con "
             "que respondió Starbucks a cada una."),
    store=dict(
        steps=[("Contribución por bebida", "4,50 $ × 60% = **2,70 $**"), ("Bebidas al año", "350.000 $ / 2,70 $ = **129.600**"),
               ("Bebidas al día", "129.600 / 360 días = **360**"), ("Frente a una tienda madura", "360 / 450 = **80%** de sus ventas")],
        below="por debajo de 360 bebidas al día la tienda pierde dinero", profit="beneficio", be="punto muerto 360", mature="tienda madura: 450",
        head="90 bebidas de margen (20%)", axis="bebidas al día por tienda",
        mean="Una tienda nueva debe llegar al 80% de las ventas de una tienda madura para dejar de perder dinero. Las mejores ubicaciones suben "
             "los costes fijos y, con ellos, el punto muerto: por eso Starbucks abrió ciudad a ciudad, con socios que pagaban el alquiler de las primeras tiendas.",
        mean_t="Qué significa",
        desc="Descripción: punto muerto de una tienda de Starbucks en China, ilustrativo: 4,50 dólares por bebida con un 60 por ciento de "
             "contribución son 2,70; 350.000 dólares de costes fijos al año entre 2,70 son 129.600 bebidas, 360 al día, el 80 por ciento de las 450 de una tienda madura."),
    mode=dict(
        t="Beneficio de Starbucks en una región (M$ al año)", x="tiendas en la región", partner="con un socio", own="tiendas propias",
        cross="cruce: 250 tiendas", lab1300="1.300 tiendas (este de China, 2017)",
        calc_t="Las cuentas (ilustrativo)",
        calc="Cada tienda vende **1 M$** al año.\n\nCon socio: Starbucks gana el **10%** de las ventas de la tienda y no soporta costes regionales.\n\n"
             "Propias: el **20%** de las ventas, menos **25 M$** al año de costes regionales (tueste, logística, directivos).\n\n"
             "Cruce: 25 / (0,20 − 0,10) = **250 tiendas**.\n\nCon 1.300 tiendas: propias **235 M$** frente a **130 M$**.",
        desc="Descripción: beneficio anual de Starbucks en una región china según su número de tiendas, ilustrativo: con socio, 0,10 millones "
             "de dólares por tienda; con tiendas propias, 0,20 por tienda menos 25 millones de costes regionales; las líneas se cruzan en 250 "
             "tiendas; con 1.300 tiendas las propias ganan 235 millones frente a 130."),
    ma=dict(
        root="¿Debe X comprar Y, y a qué precio?",
        rows=[("¿Comprar, y no crear ni aliarse?", "el objetivo: contenidos, capacidades, clientes", "crear, aliarse o comprar (7.4.1), Ansoff (7.1.1)",
               "plazo y coste de crearlo nosotros"),
              ("¿Cuánto vale por sí sola?", "el mercado y los resultados de la empresa objetivo", "cinco fuerzas (3.3.1), BCG/GE (4.5.1), VAN (5.4.1)",
               "EBITDA × múltiplo; cotización antes de la oferta"),
              ("¿Qué sinergias?", "ganancias de costes e ingresos al combinarse", "solapamiento en la cadena de valor (4.2.1), sinergias (7.5.1)",
               "VA = sinergia anual tras impuestos / tasa de descuento"),
              ("¿Cuánto podemos pagar como máximo?", "precio máximo, prima, financiación", "puente de sinergias (7.5.1), VAN (5.4.1)",
               "máximo = independiente + VA sinergias − integración"),
              ("¿Qué podría romperla?", "reguladores, financiación, integración, rivales", "7S (10.2.1), Lewin (10.4.1), cinco fuerzas (3.3.1)",
               "parte de las sinergias que consume la prima")],
        rule="Compra solo si el precio queda por debajo del valor independiente + VA de las sinergias − costes de integración, con un plan de "
             "quién integra qué; si no, retírate.",
        desc="Descripción: la plantilla de fusiones y adquisiciones: la pregunta a la izquierda, cinco ramas (por qué comprar, valor "
             "independiente, sinergias, precio máximo, riesgos), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    ma_c=dict(
        head="Disney y 21st Century Fox, 2017–2019: los datos",
        rows=[("¿Por qué comprar?", "Disney+ necesitaba un gran catálogo, más suscriptores y presencia exterior en 2019; crearlos llevaría décadas",
               "motivo sólido", "green"),
              ("Independiente", "dos estudios (Avatar, X-Men, Los Simpson), FX, National Geographic, Star India, el 30% de Hulu y el 39% de Sky",
               "activos valiosos", "green"),
              ("Sinergias", "unos 2.000 M$ al año de ahorro de costes anunciados; ingresos de Fox en Disney+, control de Hulu, Hotstar de Star India",
               "grandes, la mitad inciertas", "orange"),
              ("Precio", "pactado en 52.400 M$ en acciones (2017); tras la oferta de Comcast de 65.000 M$ en efectivo, 71.300 M$ en efectivo y "
               "acciones (2018)", "prima inflada", "red"),
              ("Riesgos", "22 cadenas deportivas regionales que vender; deuda para la mitad en efectivo; dos estudios y dos culturas que fusionar",
               "reales y costosos", "orange")],
        dec="Comprar, porque nada más daba contenidos en 2019; pero el precio quedó cerca del máximo, así que el valor dependía de las sinergias "
            "de ingresos del streaming.",
        desc="Descripción: la plantilla de fusiones y adquisiciones aplicada a la compra de 21st Century Fox por Disney: los datos y un "
             "veredicto por rama, y la decisión: comprar, con un precio cercano al máximo."),
    mamodes=dict(
        cols=[("Crear", "grey"), ("Aliarse: licenciar", "grey"), ("Comprar Fox", "blue")],
        rows=[("Qué aporta", ["películas y series propias nuevas", "derechos de títulos de otros estudios", "estudios de Fox, FX, Nat Geo, Star India, parte de Hulu"]),
              ("Rapidez", ["décadas para igualar un catálogo", "rápida", "al cierre (2019)"]),
              ("Control", ["total", "bajo: los dueños guardaban sus títulos para sus servicios", "total"]),
              ("Coste", ["miles de millones al año, repartidos", "derechos cada año", "71.300 M$ de una vez"]),
              ("Veredicto", ["demasiado lento para 2019", "una puerta que se cerraba", "la única vía a tiempo"])],
        vtones=["red", "orange", "green"],
        rule="La regla de 7.4.1: comprar cuando la rapidez y el control pesan más que el coste y existe una empresa objetivo; la propia Disney "
             "había dejado de licenciar sus películas a Netflix.",
        desc="Descripción: tres formas de llenar el servicio de streaming de Disney, crear, licenciar o comprar Fox, comparadas por lo que "
             "aporta cada una, rapidez, control y coste; solo la compra llegaba a tiempo para 2019."),
    maprice=dict(
        t="Un precio máximo para Fox (miles de M$)", axis="el eje empieza en 40.000 M$",
        cols=["primer precio\npactado, 2017", "+ VA de las\nsinergias de\ncostes", "− integración\n(ilustrativo)", "= precio\nmáximo", "precio\npagado, 2018"],
        gap="1.100 M$\npor encima", calc_t="El cálculo",
        calc="Partida: el primer precio pactado, **52.400 M$**, como valor de los activos antes de la puja.\n\n"
             "Sinergias de costes: 2.000 M$ × (1 − 21% de impuestos) = 1.580 M$ al año; al 8% (ilustrativo): **19.800 M$**.\n\n"
             "Costes de integración (ilustrativo): **−2.000 M$**.\n\nMáximo: 52.400 + 19.800 − 2.000 = **70.200 M$**.\n\n"
             "Pagó **71.300 M$**: las sinergias de ingresos tenían que cubrir el resto.",
        desc="Descripción: un puente de valor para Fox: el primer precio pactado, 52.400 millones de dólares, más 19.800 de sinergias de "
             "costes a valor actual, menos 2.000 de integración, da un precio máximo de 70.200, frente a 71.300 pagados."),
    maafter=dict(
        boxes=[("Reguladores: venta de activos", "red", "la aprobación en EE. UU. exigía vender las 22 cadenas deportivas regionales de Fox: "
                "Sinclair las compró en 2019 por unos 10.600 M$, menos de lo que se valoraban un año antes"),
               ("Financiación: deuda, aliviada", "orange", "la mitad del precio en efectivo, en parte prestado; el 39% de Sky en manos de Fox "
                "pasó a Comcast por unos 15.000 M$ en efectivo, que llegaron a Disney con la operación"),
               ("Integración: el gran coste", "red", "se fusionaron dos estudios, con miles de despidos; las primeras películas de Fox con "
                "Disney perdieron dinero; el estudio de animación Blue Sky cerró en 2021"),
               ("Clientes: llegó la sinergia", "green", "Disney+ se lanzó en noviembre de 2019 con títulos de Fox como Los Simpson y superó "
                "los 100 millones de suscriptores en marzo de 2021")],
        verdict="Veredicto: el motivo se cumplió y Disney+ creció deprisa, pero el precio no dejaba margen para los problemas de integración: el valor de la operación depende del streaming.",
        desc="Descripción: la rama de riesgos revisada tras el cierre: los reguladores obligaron a vender las cadenas deportivas regionales, "
             "la venta de Sky alivió la mitad en efectivo, la integración costó empleos, películas y un estudio, y Disney+ superó los 100 millones de suscriptores."),
    profit=dict(
        root="El beneficio cae: ¿por qué y cómo corregirlo?",
        rows=[("¿Somos nosotros o el sector?", "¿caen también los márgenes de los rivales?", "benchmarking (4.4.1), cinco fuerzas (3.3.1), ciclo de vida (6.6.1)",
               "nuestro margen y cuota frente a los del rival más cercano"),
              ("¿Qué inductor de ingresos cayó?", "clientes × frecuencia × gasto", "árbol de rentabilidad (5.1.1)", "cambio de cada inductor y su efecto en €"),
              ("¿Qué inductor de costes subió?", "variables por unidad, fijos en total", "cadena de valor (4.2.1), inductores de coste (6.2.1), GAO (5.3.1)",
               "coste por unidad; GAO = contribución / beneficio"),
              ("¿Qué palancas encajan con la estrategia?", "de diferenciador o de líder en costes", "estrategias genéricas (6.1.1), Bowman (6.4.1)",
               "volumen que exige bajar precio: m / (m − bajada) − 1"),
              ("¿Podemos comprar escala?", "fusión o compra para bajar costes", "plantilla de M&A (12.2.1), sinergias (7.5.1)",
               "sinergias de costes en % de la brecha de beneficio")],
        rule="Actúa sobre el nodo que se movió con dos o tres palancas que encajen con cómo compite la empresa, cada una con su efecto en €; "
             "nunca recortes costes para curar un problema de ingresos.",
        desc="Descripción: la plantilla de rentabilidad: la pregunta a la izquierda, cinco ramas (nosotros o el sector, ingresos, costes, "
             "palancas que encajan, comprar escala), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    profit_c=dict(
        head="Ryanair, ejercicios a marzo de 2014 y 2015: los datos",
        rows=[("¿Nosotros o el sector?", "easyJet presentó beneficios récord en 2013 y 2014 mientras Ryanair lanzaba dos avisos de beneficios en "
               "el otoño de 2013", "nosotros, no el sector", "red"),
              ("Ingresos", "los pasajeros aún crecieron un 3%, hasta 81,7 millones, pero se bajaron tarifas para llenar asientos: el beneficio por "
               "pasajero cayó de 7,2 € a 6,4 €", "el nodo que se movió", "red"),
              ("Costes", "el combustible, el mayor coste, seguía alto; aviones, tripulaciones y aeropuertos se pagan por vuelo: casi todo es fijo",
               "amplificó la caída", "orange"),
              ("Palancas que encajan", "un líder en costes cuyas molestias al cliente le restaban pasajeros: asiento asignado, segundo bulto, "
               "menos cargos, una app", "arreglos baratos, coste intacto", "green"),
              ("¿Comprar escala?", "la Comisión Europea había bloqueado sus ofertas por Aer Lingus en 2007 y 2013", "cerrada", "blue")],
        dec="Mantener el coste más bajo, quitar las molestias baratas de arreglar y llenar los aviones a mejor tarifa; KPI: ocupación y "
            "tarifa. Resultado: 88% y 867 M€ (ejercicio a marzo de 2015).",
        desc="Descripción: la plantilla de rentabilidad aplicada a Ryanair entre 2013 y 2015: los datos y un veredicto por rama, y la "
             "decisión: mantener la ventaja en costes y arreglar las molestias al cliente."),
    pax=dict(
        years=["ejercicio a\nmarzo 2013", "ejercicio a\nmarzo 2014", "ejercicio a\nmarzo 2015"],
        rows=[("Pasajeros (millones)", ["79,3", "81,7", "90,6"], ["+3%", "+11%"]),
              ("Beneficio por pasajero (€)", ["7,2", "6,4", "9,6"], ["−11%", "+50%"]),
              ("Beneficio neto (M€)", ["569", "523", "867"], ["−8%", "+66%"])],
        ops=["×", "="],
        note="Los pasajeros crecieron los dos años, así que la caída de 2014 vino del beneficio por pasajero, que la propia Ryanair atribuyó a "
             "las tarifas rebajadas para llenar asientos. En 2015 subieron los dos nodos: más pasajeros y más beneficio por cada uno.",
        note_t="El nodo que se movió",
        desc="Descripción: el beneficio de Ryanair dividido en pasajeros por beneficio por pasajero en los ejercicios a marzo de 2013, 2014 y "
             "2015: 79,3, 81,7 y 90,6 millones de pasajeros; 7,2, 6,4 y 9,6 euros por pasajero; 569, 523 y 867 millones de euros de beneficio."),
    levers=dict(
        heads=["Palanca (2013–2014)", "Nodo que mueve", "Lo que le costó a Ryanair"],
        rows=[("Asiento asignado", "clientes: familias y grupos", "nada; un cargo nuevo por elegir asiento", "green"),
              ("Un segundo bulto de mano gratis", "clientes: fin de una molestia diaria", "muy poco", "green"),
              ("Menos cargos por maletas y tarjetas de embarque", "clientes y el precio que perciben", "algo de ingresos por cargos", "orange"),
              ("Web y app nuevas", "clientes: reservar más fácil", "gasto en informática", "orange"),
              ("Tarifa Business Plus", "gasto por pasajero: viajeros de negocios", "una fuente nueva de ingresos", "green"),
              ("Vuelos a aeropuertos principales", "clientes: viajeros de negocios", "tasas aeroportuarias más altas", "orange")],
        out="Ejercicio a marzo de 2015: factor de ocupación **88%**, pasajeros **+11%** hasta 90,6 millones, beneficio neto **+66%** hasta "
            "**867 M€**; coste unitario aún el más bajo.",
        desc="Descripción: las palancas del programa Always Getting Better de Ryanair, el nodo del árbol de rentabilidad que mueve cada una y "
             "lo que costó, y el resultado del ejercicio a marzo de 2015."),
    dol=dict(
        groups=[("Ejercicio a marzo 2014", 3, -8), ("Ejercicio a marzo 2015", 11, 66)],
        vol="pasajeros", prof="beneficio neto",
        calc_t="El apalancamiento operativo en acción",
        calc="GAO ≈ % de cambio del beneficio / % de cambio del volumen = 66 / 11 ≈ **6** (aproximado: también se movieron tarifas y combustible).\n\n"
             "Por qué: aviones, tripulaciones y aeropuertos se pagan por vuelo, lleno o no, así que cada pasajero extra es casi todo beneficio.\n\n"
             "Al revés: con un GAO de 6, un 1% menos de pasajeros a la misma tarifa cuesta cerca del **6%** del beneficio.",
        note="El mismo apalancamiento corta en los dos sentidos: en 2014 una pequeña bajada de tarifas convirtió un 3% más de pasajeros en un 8% menos de beneficio (5.3.1).",
        desc="Descripción: variación de pasajeros y de beneficio de Ryanair: más 3 por ciento de pasajeros y menos 8 por ciento de beneficio "
             "en el ejercicio a marzo de 2014; más 11 por ciento de pasajeros y más 66 por ciento de beneficio en el de 2015; un apalancamiento operativo cercano a 6."),
    growth=dict(
        root="¿Cómo crecemos de A € a B €?",
        rows=[("¿Cuánto mide la brecha?", "objetivo frente a donde lleva la inercia", "objetivos SMART (2.2.1)", "brecha = objetivo − base × (1 + g)ⁿ"),
              ("¿Dónde podemos crecer?", "productos y mercados actuales o nuevos", "Ansoff (7.1.1), tamaño de mercado (3.6.1)", "cada opción: € × probabilidad"),
              ("¿Qué negocios reciben el dinero?", "donde la posición y el rendimiento son mejores", "BCG (4.5.1), McKinsey/GE (4.6.1)",
               "crecimiento del mercado, cuota relativa, margen"),
              ("¿Cómo crecemos?", "orgánico, alianza o adquisición", "crear, aliarse o comprar (7.4.1), modos de entrada (9.3.1)",
               "coste, plazo hasta los ingresos, control"),
              ("¿Podemos hacerlo?", "capacidades, encaje con el centro, financiación", "VRIO (4.3.1), el centro (7.3.1), VAN (5.4.1)",
               "inversión y VAN por opción")],
        rule="Suma opciones ponderadas por probabilidad, primero las más seguras, hasta cubrir la brecha; entra en diversificación solo con un "
             "vínculo de capacidades y ten un plan B para la opción mayor.",
        desc="Descripción: la plantilla de crecimiento: la pregunta a la izquierda, cinco ramas (la brecha, dónde crecer, qué negocios, cómo, "
             "viabilidad), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    growth_c=dict(
        head="Los servicios de Apple, ejercicios 2016 a 2020: los datos",
        rows=[("Brecha", "meta: duplicar 24.300 M$ en el ejercicio 2020, un 19% anual; la inercia sola, a un 10% ilustrativo, llega a 35.600 M$",
               "unos 13.000 M$ que llenar", "orange"),
              ("Dónde", "más a sus usuarios (iCloud, Music, AppleCare), servicios nuevos (Arcade, TV+, News+, Card), aparatos de otras marcas",
               "tres casillas de Ansoff", "green"),
              ("Qué negocio", "los servicios daban un margen bruto de unos dos tercios, el doble que su hardware, cuando el iPhone se estancaba",
               "invertir", "green"),
              ("Cómo", "sobre todo desarrollo propio; compra de Beats (2014) para Apple Music; alianza con Goldman Sachs para la Card",
               "crear, comprar y aliarse", "blue"),
              ("¿Podemos?", "unos 1.500 millones de aparatos activos en 2020, cada uno con una cuenta y un medio de pago", "sí: la base", "green")],
        dec="Cerrar la brecha primero desde la base instalada y después con servicios nuevos; KPI: suscripciones de pago e ingresos por servicios. "
            "Resultado: 53.800 M$ en el ejercicio 2020.",
        desc="Descripción: la plantilla de crecimiento aplicada a los servicios de Apple entre 2016 y 2020: los datos y un veredicto por rama, "
             "y la decisión: crecer desde la base instalada y después con servicios nuevos."),
    gap=dict(
        t="Ingresos por servicios de Apple (miles de M$), del ejercicio 2016 a la meta de 2020",
        cols=[("ejercicio\n2016", 0, 24.3, "grey", "24,3"), ("inercia\n10% anual", 24.3, 35.6, "light", "+11,3"),
              ("más a sus\nusuarios", 35.6, 41.0, "blue", "+5,4"), ("servicios\nnuevos", 41.0, 45.8, "blue", "+4,8"),
              ("otros aparatos,\npaíses", 45.8, 48.6, "orange", "+2,8"), ("meta,\nejercicio 2020", 0, 48.6, "green", "48,6")],
        goal="meta 48.600 M$", actual="real, ejercicio 2020: 53.800 M$", gapl="brecha\n13.000 M$",
        calc="Meta: 2 × 24,3 = **48.600 M$**, un 19% anual. Inercia a un 10% ilustrativo: 24,3 × 1,1⁴ = 35.600 M$; brecha **13.000 M$**. "
             "Opciones ponderadas (ilustrativo): 5,4 + 4,8 + 2,8 = **13.000 M$**. Resultado publicado: **53.800 M$**.",
        desc="Descripción: una cascada desde los 24.300 millones de dólares de ingresos por servicios de Apple en el ejercicio 2016: la inercia "
             "suma 11.300, más ventas a sus usuarios 5.400, servicios nuevos 4.800, otros aparatos y países 2.800, hasta la meta de 48.600; el resultado publicado fue 53.800."),
    ansoff=dict(
        cells=[["Apple Music en Android, la app de TV en otros televisores, países nuevos: 4.000 M$ × 70% = **2.800 M$**",
                "no hace falta para esta brecha; la casilla más arriesgada"],
               ["más iCloud, Music, AppleCare y App Store en 1.500 millones de aparatos: 6.000 M$ × 90% = **5.400 M$**",
                "Arcade, TV+, News+, Card, Apple One: 8.000 M$ × 60% = **4.800 M$**"]],
        titles=[["Desarrollo de mercados", "Diversificación"], ["Penetración", "Desarrollo de productos"]],
        xt=["servicios actuales", "servicios nuevos"], yt=["usuarios\nnuevos", "usuarios\nactuales"],
        calc_t="Dimensionadas y ponderadas",
        calc="Cada casilla: $ si sale bien × probabilidad (ilustrativo).\n\nSuma: 5,4 + 4,8 + 2,8 = **13.000 M$**, la brecha.\n\n"
             "La penetración aporta el **42%**: la base instalada es la capacidad que la hace probable (VRIO).\n\n"
             "Resultado publicado: **53.800 M$**, 5.200 M$ por encima de la meta.",
        desc="Descripción: la matriz de Ansoff con las opciones de servicios de Apple, dimensionadas y ponderadas: penetración 5.400 millones "
             "de dólares, desarrollo de productos 4.800, desarrollo de mercados 2.800, diversificación vacía; juntas 13.000, la brecha."),
    gmodes=dict(
        heads=["Servicio", "Método", "Por qué ese método"],
        rows=[("Apple Music (2015)", "Comprar: Beats, 2014, unos 3.000 M$", "un servicio, un equipo y contactos en la música, deprisa", "orange"),
              ("Apple TV+ (2019)", "Crear: series originales propias", "control de una línea totalmente nueva", "blue"),
              ("Apple Card (2019)", "Aliarse: Goldman Sachs, Mastercard", "la licencia y el balance de un banco, que Apple no tenía", "green"),
              ("Apple Arcade (2019)", "Aliarse: juegos pagados por Apple, hechos por estudios externos", "juegos que no podía hacer ella", "green"),
              ("iCloud, App Store, AppleCare", "Crear", "plataformas propias, ligadas a sus aparatos", "blue")],
        rule="La regla de 7.4.1: comprar lo que se necesita deprisa, aliarse para lo que no se puede hacer solo, crear lo que hay que controlar.",
        desc="Descripción: los servicios nuevos de Apple y el método de cada uno: Apple Music con la compra de Beats, Apple TV+ e iCloud con "
             "desarrollo propio, la Apple Card y Apple Arcade con socios."),
    bm=dict(
        root="¿Modelo A o modelo B?",
        rows=[("¿Cómo gana dinero cada uno?", "quién paga, por qué, con qué frecuencia", "lienzo (2.6.1), matriz DBM (8.1.1)", "ingresos por cliente y año"),
              ("¿Cuánto cuesta cada uno?", "captación, coste de servir, plataforma", "economía unitaria (5.5.1), GAO (5.3.1)",
               "CAC; contribución por cliente; costes fijos"),
              ("¿Cuánto vale un cliente?", "cuánto tiempo se queda y paga", "economía unitaria (5.5.1)", "LTV = contribución anual / abandono; LTV/CAC"),
              ("¿Qué tamaño, con qué riesgo?", "base de equilibrio, bache de transición, rivales", "punto muerto (5.2.1), plataformas (8.2.1)",
               "clientes de equilibrio = fijos / contribución"),
              ("¿Cuál encaja con cómo competimos?", "estrategia, recursos, costes de cambio", "estrategias genéricas (6.1.1), VRIO (4.3.1)",
               "capacidades que crear y su coste")],
        rule="Elige el modelo con mejor LTV/CAC que la empresa pueda financiar durante la transición, después de estresar el abandono, su "
             "hipótesis clave.",
        desc="Descripción: la plantilla de modelos de negocio: la pregunta a la izquierda, cinco ramas (ingresos, costes, valor del cliente, "
             "escala y riesgo, encaje), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    bm_c=dict(
        head="Adobe: Creative Suite (A) o Creative Cloud (B), 2013: los datos",
        rows=[("Cómo gana", "A: hasta unos 2.600 $ una vez, más actualizaciones de pago que muchos se saltaban; B: unos 50 $ al mes mientras "
               "el usuario sigue", "B, por cliente", "green"),
              ("Qué cuesta", "una copia más no cuesta casi nada en los dos; B añade servicios en la nube pero reduce la piratería y el precio de entrada",
               "parecido", "blue"),
              ("Valor del cliente", "B vale más si los usuarios se quedan: los archivos y las habilidades de los diseñadores están atados a Adobe",
               "B, si el abandono es bajo", "green"),
              ("Escala y riesgo", "los ingresos cayeron un 8% en el ejercicio 2013 al llegar mes a mes; los usuarios protestaron con una petición en línea",
               "un bache que financiar", "orange"),
              ("Encaje", "el estándar profesional, usado cada día de trabajo: el perfil que encaja con una suscripción", "encaja", "green")],
        dec="Pasar solo a suscripción y financiar el bache; KPI: suscriptores y abandono. Los ingresos subieron de 4.060 M$ (ejercicio 2013) a "
            "7.300 M$ (2017).",
        desc="Descripción: la plantilla de modelos de negocio aplicada al paso de Adobe de las licencias de Creative Suite a Creative Cloud: "
             "los datos y un veredicto por rama, y la decisión: solo suscripción."),
    ltv=dict(
        t="Valor de vida de un cliente ($, ilustrativo)", lic="licencia (A)", sub="suscripción (B)",
        groups=[("abandono 10%: se\nquedan 10 años", 3420, 5400), ("abandono 20%: se\nquedan 5 años", 2880, 2700)],
        calc_t="El cálculo",
        calc="**A**: 2.600 $ una vez + una actualización de 600 $ cada 2 años que compra la mitad: 10 años = 3.800 $; 5 años = 3.200 $. × 90% "
             "de margen: **3.420 $** y **2.880 $**.\n\n**B**: 50 $ × 12 = 600 $ al año × 90% = 540 $; LTV = 540 / abandono: **5.400 $** al 10%, "
             "**2.700 $** al 20%.\n\nCon abandono bajo, B vale **1,6 veces** A; con el doble de abandono, menos.",
        desc="Descripción: valor de vida de un cliente, ilustrativo: con un abandono del 10 por ciento, el comprador de licencia vale 3.420 "
             "dólares y el suscriptor 5.400; con un 20 por ciento, 2.880 y 2.700."),
    dip=dict(
        l_t="Un cliente: ingresos acumulados ($, ilustrativo)", r_t="Ingresos de Adobe (miles de M$, ejercicios)",
        lic="licencia: 2.600 $ el primer día", sub="suscripción: 600 $ al año", yr="años",
        years=["2011", "2012", "2013", "2014", "2015", "2016", "2017"], vals=[4.22, 4.40, 4.06, 4.15, 4.80, 5.85, 7.30],
        down="−8%", up="+80% en cuatro años",
        note="Un cliente que habría pagado 2.600 $ de golpe ahora paga 600 $ al año: los ingresos bajan mientras la base cambia de modelo y después crecen.",
        desc="Descripción: a la izquierda, ingresos acumulados de un cliente, ilustrativo: la licencia paga 2.600 dólares el primer día y la "
             "suscripción 600 al año; a la derecha, ingresos de Adobe en miles de millones: 4,22, 4,40, 4,06, 4,15, 4,80, 5,85 y 7,30 de 2011 a 2017."),
    ops=dict(
        root="¿Cómo reducimos costes o servimos mejor?",
        rows=[("¿Cuánta demanda atendemos?", "pedidos, picos, pedidos pendientes", "árbol de rentabilidad (5.1.1), tamaño de mercado (3.6.1)",
               "unidades por periodo; pico frente a media"),
              ("¿Podemos comprar mejor?", "proveedores: cuántos y con cuánto poder", "poder de proveedores (3.3.1), fabricar o comprar (7.2.1)",
               "peso de cada insumo en el coste de ventas"),
              ("¿Dónde pierde capacidad la producción?", "paradas, ciclos lentos, defectos", "cadena de valor (4.2.1), inductores de coste (6.2.1)",
               "OEE = disponibilidad × rendimiento × calidad"),
              ("¿Cómo llega el producto al cliente?", "almacén, transporte, última milla", "costes de transacción (7.2.1), cadena de valor (4.2.1)",
               "coste por entrega; días de stock; % de daños"),
              ("¿Es suficiente el servicio?", "plazo de entrega, defectos, reclamaciones", "KPI de procesos del CMI (10.7.1)",
               "plazo; tasa de servicio; reclamaciones por 100")],
        rule="Alivia el cuello de botella y sube el OEE antes de comprar capacidad; invierte solo si la capacidad oculta no cierra la brecha, y "
             "comprueba el VAN.",
        desc="Descripción: la plantilla de operaciones: la pregunta a la izquierda, cinco ramas que siguen el flujo (demanda, aprovisionamiento, "
             "producción, distribución, servicio), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    ops_c=dict(
        head="El Model 3 de Tesla, 2017–2018: los datos",
        rows=[("Demanda", "unas 325.000 reservas la primera semana; 5.000 coches por semana prometidos para finales de 2017", "muy por encima de la producción", "blue"),
              ("Aprovisionamiento", "módulos de batería de la Gigafactory de Nevada, cuya línea automatizada fue lenta al principio",
               "un primer cuello de botella", "orange"),
              ("Producción", "el montaje final de Fremont dependía de robots que se paraban e iban lentos; las líneas se pararon a principios de "
               "2018 para arreglarlas", "el gran cuello de botella", "red"),
              ("Distribución", "al subir la producción en 2018, entregar miles de coches por semana desbordó la red de entregas propia de Tesla",
               "el siguiente cuello", "orange"),
              ("Servicio", "los compradores esperaron meses más de lo prometido: se fabricaron 2.425 coches en el último trimestre de 2017",
               "por debajo de lo prometido", "red")],
        dec="Subir el OEE de las líneas existentes (menos automatización, arreglar los puestos que se paran) y después añadir una línea en "
            "una carpa: unos 5.000 por semana a finales de junio de 2018.",
        desc="Descripción: la plantilla de operaciones aplicada a la subida de producción del Model 3 de Tesla: los datos y un veredicto por "
             "etapa, y la decisión: arreglar primero las líneas existentes y después añadir una línea en una carpa."),
    oee=dict(
        rows=[("Capacidad nominal", 5000, None, "100%"), ("Disponibilidad 75%", 3750, "−1.250: paradas", "75%"),
              ("Rendimiento 70%", 2625, "−1.125: ciclos lentos de los robots", "52,5%"), ("Calidad 80%", 2100, "−525: retoques", "42%")],
        unit="coches por semana",
        out="OEE = 0,75 × 0,70 × 0,80 = **42%**: unos 2.100 coches buenos por semana. Solo con el rendimiento al 90%: 0,75 × 0,90 × 0,80 = 54%, "
            "**2.700**, sin línea nueva.",
        desc="Descripción: una cascada de OEE ilustrativa para la línea del Model 3 en la primavera de 2018: 5.000 coches por semana de "
             "capacidad nominal, 3.750 tras las paradas, 2.625 tras los ciclos lentos y 2.100 coches buenos tras los retoques: un OEE del 42 por ciento."),
    ramp=dict(
        t="Model 3 fabricados por trimestre (publicado)",
        q=["T3\n2017", "T4\n2017", "T1\n2018", "T2\n2018", "T3\n2018"], v=[260, 2425, 9766, 28578, 53239],
        ev1="líneas paradas para\narreglar la automatización", ev2="línea en carpa,\njunio 2018",
        calc_t="Capacidad oculta, después nueva (ilustrativo)",
        calc="Antes: dos líneas de 5.000 por semana con un OEE del **42%**: 2.100.\n\nArregladas: menos automatización, menos paradas: OEE "
             "**65%**: 3.250.\n\nLínea en carpa de 2.500 al 70%: **1.750**.\n\nTotal **5.000 por semana**, alcanzado la última semana de junio de 2018.",
        desc="Descripción: producción del Model 3 por trimestre según lo publicado, 260, 2.425, 9.766, 28.578 y 53.239 coches del tercer "
             "trimestre de 2017 al tercero de 2018, con las paradas para arreglar la automatización y la línea en carpa; un OEE ilustrativo antes y después."),
    launch=dict(
        root="¿Debemos lanzar X, y cómo?",
        rows=[("¿Quién tiene el problema?", "el problema, la solución actual, la DAP", "Lean Canvas (2.6.1)", "% de entrevistas con el problema; DAP"),
              ("¿Es el mercado bastante grande?", "TAM, SAM, SOM", "tamaño de mercado (3.6.1)", "SOM en € en el año 3"),
              ("¿Por qué nos elegirían?", "la ventaja frente a los sustitutivos", "ERRC (6.5.1), estrategias genéricas (6.1.1)", "precio frente a sustitutivos; € ahorrados"),
              ("¿Funciona la economía unitaria?", "CAC, LTV, punto muerto, caja", "economía unitaria (5.5.1), punto muerto (5.2.1)",
               "clientes de equilibrio; meses de caja"),
              ("¿Cómo captar primeros clientes?", "primer segmento, canal, socios", "canales del lienzo (2.6.1)", "CAC por canal"),
              ("¿Cómo lo probamos barato?", "primero la hipótesis más arriesgada", "Lean Startup (2.5.1)", "métrica del MVP frente a un umbral fijado")],
        rule="Lanza a escala solo cuando el SOM supere los clientes de equilibrio y el MVP supere un umbral fijado antes de la prueba: perseverar, "
             "iterar o pivotar.",
        desc="Descripción: la plantilla de lanzamiento: la pregunta a la izquierda, seis ramas (problema, tamaño de mercado, ventaja, economía "
             "unitaria, primeros clientes, prueba), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    launch_c=dict(
        head="Dropbox, 2007–2010: los datos",
        rows=[("Problema", "la gente movía archivos enviándoselos por correo o en memorias USB; las herramientas existentes eran torpes",
               "real y extendido", "green"),
              ("Mercado", "cualquiera con más de un ordenador; en 2018, más de 500 millones de usuarios registrados, unos 11 millones de pago",
               "enorme, pocos pagan", "orange"),
              ("Ventaja", "una carpeta que simplemente funciona en todos los ordenadores, frente a instalaciones, subidas y copias", "sencillez", "green"),
              ("Economía unitaria", "freemium: los usuarios gratis cuestan almacenamiento; la publicidad en buscadores costaba 233–388 $ por "
               "cliente de pago de un producto de 99 $ al año", "anuncios inviables", "red"),
              ("Primeros clientes", "un vídeo de demostración para los pioneros y después un programa de recomendación con espacio gratis para "
               "los dos", "recomendaciones", "green"),
              ("Prueba", "el vídeo antes que el producto: la lista de espera de la beta pasó de unas 5.000 a 75.000 personas en una noche",
               "perseverar", "green")],
        dec="Lanzar en freemium y crecer con recomendaciones, no con anuncios; KPI: altas y porcentaje que paga. Los usuarios pasaron de unos "
            "100.000 (2008) a unos 4 millones (principios de 2010).",
        desc="Descripción: la plantilla de lanzamiento aplicada a Dropbox: los datos y un veredicto por rama, y la decisión: lanzar en "
             "freemium y crecer con recomendaciones."),
    mvp=dict(
        boxes=[("La hipótesis más arriesgada", "que la gente quiere sincronizar lo bastante como para apuntarse a un producto que no ha probado"),
               ("El MVP", "un vídeo de tres minutos del prototipo sincronizando archivos, publicado para los pioneros"),
               ("Umbrales fijados antes (ilustrativo)", "la lista se duplica en una semana: perseverar\ncrece, pero menos: iterar el mensaje\nno sube: pivotar")],
        loop=[("Crear", "el vídeo, no el producto para todos los sistemas"), ("Medir", "altas en la lista de espera de la beta"),
              ("Aprender", "unas 5.000 → 75.000 en una noche: perseverar")],
        next="siguiente vuelta:\nel producto",
        note="La prueba costó días de trabajo; equivocarse sin ella habría costado años de ingeniería.",
        desc="Descripción: la primera vuelta crear, medir, aprender de Dropbox: la hipótesis más arriesgada, el vídeo como MVP, los umbrales "
             "fijados antes de la prueba y el resultado: la lista de espera pasó de unas 5.000 a 75.000 personas en una noche."),
    cac=dict(
        t="Lo que costaba ganar un cliente de pago, frente a lo que paga ($)",
        rows=[("Buscadores: CAC", 233, 388, "red"), ("Precio del producto, al año", 99, None, "blue"),
              ("Recomendación: espacio gratis", 5, None, "green")],
        rng="233–388 $", ill="unos pocos dólares (ilustrativo)",
        calc="Buscadores: 233 / 99 = **2,4** a 388 / 99 = **3,9 años** de ingresos para recuperar un cliente, antes de cualquier coste: inviable.\n\n"
             "Recomendaciones: espacio gratis para el usuario y para el amigo. Las altas subieron un **60%** y se quedaron ahí (cifras del fundador).",
        desc="Descripción: el coste de Dropbox para ganar un cliente de pago con publicidad en buscadores, de 233 a 388 dólares, frente a un "
             "precio de 99 dólares al año, y el programa de recomendación, cuyo coste era un poco de almacenamiento gratis."),
    som=dict(
        outer="Usuarios registrados: más de 500 millones (2018)", mid="Usuarios de pago: unos 11 millones, el 2,2%",
        inner="Ingresos 2017:\n11 millones × 112 $ al año ≈ **1.100 M$**",
        calc_t="Planificar sobre los que pagan",
        calc="El TAM parecía todo el que tuviera un ordenador; los ingresos salieron de un **2%** de los usuarios.\n\n"
             "11 / 500 = **2,2%** de conversión de gratis a pago.\n\nCada cliente de pago cubre el almacenamiento de unos **45** usuarios gratis.\n\n"
             "Clientes de equilibrio = costes fijos / contribución **por cliente de pago**.",
        desc="Descripción: el embudo de Dropbox al salir a bolsa en 2018: más de 500 millones de usuarios registrados, unos 11 millones de pago, "
             "el 2,2 por ciento, a unos 112 dólares al año, 1.100 millones de ingresos en 2017."),
    turn=dict(
        root="El plan no da resultados: ¿por qué y qué hacemos?",
        rows=[("¿Dónde está la desviación?", "real frente a plan, unidad a unidad", "lectura de los anexos (1.4.1)", "cumplimiento = real / plan; margen por unidad"),
              ("¿Falla la estrategia?", "¿sigue encajando con el mercado?", "matriz (10.1.1), cinco fuerzas (3.3.1)", "precio y cuota frente a rivales; demanda"),
              ("¿Falla la ejecución?", "estructura, sistemas, personas, estilo", "7S (10.2.1), estructura (10.3.1)", "plazo, rotación, reclamaciones, retrasos"),
              ("¿Qué corregimos?", "estrategia, organización, modo o salida", "Lewin (10.4.1), modos de entrada (9.3.1), salida (7.6.1)",
               "coste de salir frente a coste de quedarse"),
              ("¿Cómo sabrá el consejo?", "KPI, metas, una regla de salida", "sistemas de control (10.6.1), CMI (10.7.1)", "de 5 a 8 KPI con metas y fechas")],
        rule="Separa estrategia y ejecución antes de decidir: cambia lo que no encaja, arregla lo que se ejecuta mal, sal de lo que no se puede "
             "salvar y liga cada decisión a un KPI.",
        desc="Descripción: la plantilla de un plan que no da resultados: la pregunta a la izquierda, cinco ramas (la desviación, la estrategia, "
             "la ejecución, la corrección, el control), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    turn_c=dict(
        head="Starbucks, 2007–2010: los datos",
        rows=[("Desviación", "las visitas a las tiendas de EE. UU. cayeron desde finales de 2007; el beneficio neto cayó un 53% en el ejercicio "
               "2008; muchas de las peores tiendas eran las más nuevas", "EE. UU., tiendas nuevas", "red"),
              ("Estrategia", "la diferenciación por la experiencia seguía encajando con el mercado; la meta de 40.000 tiendas la desbordó",
               "el plan, no la posición", "orange"),
              ("Ejecución", "máquinas automáticas, bolsas selladas sin aroma, contratación rápida y formación corta: la experiencia se diluyó",
               "la causa principal", "red"),
              ("Corrección", "menos aperturas, cierre de 600 tiendas en EE. UU. y de casi todas las de Australia, baristas reformados, café molido "
               "otra vez en tienda", "arreglar y salir", "green"),
              ("Control", "visitas y ventas comparables como señales adelantadas; beneficio neto récord de 946 M$ en el ejercicio 2010", "funcionó", "green")],
        dec="Mantener la estrategia, recortar el plan, arreglar la ejecución tienda a tienda y cerrar las unidades que no se pueden salvar; KPI: "
            "visitas a las tiendas de EE. UU.",
        desc="Descripción: la plantilla aplicada a Starbucks entre 2007 y 2010: los datos y un veredicto por rama, y la decisión: mantener la "
             "estrategia, recortar el plan y arreglar la ejecución."),
    tgap=dict(
        t="Beneficio neto (M$) y tiendas, ejercicios", yrs=["2006", "2007", "2008", "2009", "2010"], vals=[564, 673, 316, 391, 946],
        stores=["12.400", "15.000", "16.700", "16.600", "16.900"], st_l="tiendas:",
        ev1="vuelve Schultz,\nenero 2008", ev2="600 cierres en EE. UU.,\njulio 2008",
        box_t="La desviación, localizada",
        box="De 2006 a 2008 las tiendas crecieron cerca de **un tercio** y el beneficio cayó un **44%**: cada tienda ganaba menos.\n\n"
            "Cerca del **70%** de las 600 tiendas cerradas en EE. UU. en 2008 se habían abierto desde 2006: la desviación estaba en las más nuevas.\n\n"
            "Beneficio neto −53% en el ejercicio 2008 y récord de **946 M$** en 2010.",
        desc="Descripción: beneficio neto de Starbucks en millones de dólares, 564, 673, 316, 391 y 946 de los ejercicios 2006 a 2010, con "
             "las tiendas subiendo de unas 12.400 a 16.900, y marcados la vuelta de Schultz y los 600 cierres."),
    s7=dict(
        boxes=[("Estrategia", "red", "la meta de 40.000 tiendas puso el crecimiento por delante de la experiencia"),
               ("Estructura", "grey", "sin pruebas de que fuera la causa"),
               ("Sistemas", "red", "máquinas de espresso automáticas; bolsas selladas sin aroma; metas de rapidez y de aperturas"),
               ("Valores compartidos", "red", "el oficio del café y el tercer lugar, diluidos (memorando de Schultz, 2007)"),
               ("Estilo", "orange", "la atención de la dirección, en aperturas y crecimiento"),
               ("Personal", "orange", "miles de baristas nuevos contratados deprisa para tiendas nuevas"),
               ("Habilidades", "red", "se perdió el oficio del espresso: 7.100 tiendas cerradas una tarde para reformar")],
        leg=[("red", "eslabón débil"), ("orange", "tensionado"), ("grey", "no es la causa")],
        verdict="Una buena estrategia mal ejecutada, el cuadrante problema de 10.1.1, con un plan que desbordó a la organización: arreglar la "
                "ejecución, recortar el plan, mantener la posición.",
        desc="Descripción: las 7S aplicadas a Starbucks en 2007: estrategia, sistemas, valores compartidos y habilidades como eslabones "
             "débiles, estilo y personal tensionados, estructura no es la causa; una buena estrategia mal ejecutada."),
    tfix=dict(
        heads=["Causa", "Decisión (2008)", "KPI que vigilar"],
        rows=[("Plan desbordado", "menos aperturas en EE. UU.; cierre de 600 tiendas allí y de casi todas las de Australia",
               "beneficio por tienda; rendimiento de las tiendas nuevas"),
              ("Experiencia diluida", "Pike Place Roast, molido en tienda; máquinas de espresso más bajas, con el barista a la vista",
               "visitas a las tiendas de EE. UU."),
              ("Habilidades", "7.100 tiendas cerradas una tarde para formar; 10.000 encargados en una convención en Nueva Orleans",
               "puntuación de la experiencia del cliente"),
              ("Clientes que se alejan", "premios con la tarjeta de fidelización; My Starbucks Idea para sugerencias", "ventas comparables"),
              ("Costes", "empleos recortados fuera de las tiendas; ahorros en la cadena de suministro", "margen operativo")],
        out="Ejercicio 2010: beneficio neto récord de **946 M$**, tras 316 M$ en 2008.",
        desc="Descripción: las decisiones de Starbucks en 2008 ordenadas por la causa que tratan, con el indicador que sigue cada una, y el "
             "resultado: beneficio neto récord en el ejercicio 2010."),
)


# ---------------------------------------------------------------------------------------------------------------- shared drawings
def _rows_geom(n):
    return (42, 4, 22) if n >= 6 else (46, 6, 24)


def _tree(L, k):
    """The template alone: the question, one row per branch (question, course tool, number to compute), and the decision rule."""
    w, d = W[L], W[L][k]
    rows = d["rows"]
    n = len(rows)
    rh, gap, top = _rows_geom(n)
    tot = n * rh + (n - 1) * gap
    yd = top + tot + 7
    s = Svg(640, yd + 38, d["desc"])
    s.text(209, top - 9, w["h_branch"], size=10, bold=True, color="muted")
    s.text(396, top - 9, w["h_tool"], size=10, bold=True, color="blue")
    s.text(556, top - 9, w["h_num"], size=10, bold=True, color="orange")
    mid = top + tot / 2
    s.box(4, mid - 66, 86, 132, d["root"], tone="solid_blue", size=10.5, bold=True)
    first, last = top + rh / 2, top + (n - 1) * (rh + gap) + rh / 2
    s.line(90, mid, 95, mid, color="muted", sw=1.3)
    s.line(95, first, 95, last, color="muted", sw=1.3)
    for i, (name, q, tool, num_) in enumerate(rows):
        y = top + i * (rh + gap)
        cy = y + rh / 2
        s.line(95, cy, 102, cy, color="muted", sw=1.3)
        s.box(102, y, 214, rh, q, title=name, tone="grey", size=9.5, title_size=10)
        s.arrow(317, cy, 324, cy, color="blue", sw=1.2)
        s.box(326, y, 140, rh, tool, tone="blue", size=9.5)
        s.arrow(467, cy, 474, cy, color="orange", sw=1.2)
        s.box(476, y, 160, rh, num_, tone="orange", size=9.5)
    s.box(4, yd, 86, 34, w["dec_rule"], tone="solid_green", size=10, bold=True)
    s.box(102, yd, 534, 34, d["rule"], tone="green", size=10)
    return s.render()


def _filled(L, k):
    """The template filled with the case: each branch with the case evidence and a verdict, and the decision taken."""
    w, d = W[L], W[L][k]
    rows = d["rows"]
    n = len(rows)
    rh, gap, top = _rows_geom(n)
    tot = n * rh + (n - 1) * gap
    yd = top + tot + 7
    s = Svg(640, yd + 38, d["desc"])
    s.text(68, 15, w["h_br"], size=10, bold=True, color="muted")
    s.text(324, 15, d["head"], size=10.5, bold=True, color="blue")
    s.text(576, 15, w["h_ver"], size=10, bold=True, color="muted")
    for i, (name, fact, ver, tone) in enumerate(rows):
        y = top + i * (rh + gap)
        s.box(4, y, 128, rh, name, tone="grey", size=10, bold=True)
        s.box(138, y, 372, rh, fact, tone="white", size=9.5, align="start")
        s.box(516, y, 120, rh, ver, tone=tone, size=9.5, bold=True)
    s.box(4, yd, 128, 34, w["dec"], tone="solid_green", size=10.5, bold=True)
    s.box(138, yd, 498, 34, d["dec"], tone="green", size=9.5)
    return s.render()


def _table(s, heads, rows, xs, top, rh, gap=4, hsize=10, size=9.5, tone_col=None):
    """Header row and rows of boxes; rows = tuples of texts (+ an optional tone for column tone_col)."""
    for (x, wd), h in zip(xs, heads):
        s.box(x, top, wd, 24, h, tone="solid_dark", size=hsize, bold=True)
    for i, r in enumerate(rows):
        y = top + 28 + i * (rh + gap)
        for j, ((x, wd), t) in enumerate(zip(xs, r[:len(xs)])):
            tone = (r[len(xs)] if len(r) > len(xs) else "grey") if j == tone_col else ("grey" if j == 0 else "white")
            s.box(x, y, wd, rh, t, tone=tone, size=size, bold=j == 0, align="middle" if j == 0 else "start")
    return top + 28 + len(rows) * (rh + gap)


# ---------------------------------------------------------------------------------------------------------------- 12.1 market entry
def fig_entry(L):
    return _tree(L, "entry")


def ex_entry_tree(L):
    return _filled(L, "entry_c")


def ex_entry_cage(L):
    """Case: the four CAGE distances for Starbucks in China, how large, and what Starbucks did about each."""
    w, d = W[L], W[L]["cage"]
    s = Svg(640, 306, d["desc"])
    for i, (name, lvl, tone, far, did) in enumerate(d["cols"]):
        x = 8 + i * 158
        s.box(x, 6, 148, 42, lvl, title=name, tone="solid_" + tone if tone != "grey" else "grey", size=10.5, bold=True)
        s.box(x, 56, 148, 96, far, title=d["far"], tone="white", size=9.5, title_size=9.5)
        s.arrow(x + 74, 154, x + 74, 166, color="green", sw=1.4)
        s.box(x, 168, 148, 92, did, title=d["did"], tone="green", size=9.5, title_size=9.5)
    s.box(8, 268, 622, 34, d["note"], tone="grey", size=9.5)
    return s.render()


def ex_entry_store(L):
    """Case: break-even of one store in China, per day, against a mature store (illustrative)."""
    w, d = W[L], W[L]["store"]
    s = Svg(640, 268, d["desc"])
    for i, (t, b) in enumerate(d["steps"]):
        x = 8 + i * 158
        s.box(x, 10, 138, 62, b, title=t, tone="orange" if i == 3 else "blue", size=10, title_size=10)
        if i:
            s.arrow(x - 19, 41, x - 1, 41, color="fg", sw=1.4)
    X = lambda v: 40 + v * 520 / 500.0
    s.rect(X(0), 112, X(360) - X(0), 28, fill="red_s", stroke="red", rx=0)
    s.rect(X(360), 112, X(500) - X(360), 28, fill="green_s", stroke="green", rx=0)
    s.text((X(0) + X(360)) / 2, 126, d["below"], size=10, color="red", bold=True, valign="middle")
    s.text((X(360) + X(450)) / 2, 126, d["profit"], size=10, color="green", bold=True, valign="middle")
    s.line(X(360), 98, X(360), 146, color="fg", sw=1.6)
    s.line(X(450), 98, X(450), 146, color="green", sw=1.6, dash="4 2")
    s.text(X(360) - 4, 106, d["be"], size=10, anchor="end", bold=True)
    s.text(X(450) + 4, 106, d["mature"], size=10, anchor="start", bold=True, color="green")
    for v in (0, 100, 200, 300, 400, 500):
        s.text(X(v), 158, th(L, v), size=9.5, color="muted")
    s.text(X(0), 176, d["axis"], size=9.5, color="muted", anchor="start")
    s.text((X(360) + X(450)) / 2, 174, d["head"], size=10, color="orange", bold=True)
    s.box(8, 190, 624, 70, d["mean"], title=d["mean_t"], tone="green", size=10)
    return s.render()


def ex_entry_mode(L):
    """Case: profit from one region through a partner or with own stores, by number of stores (illustrative)."""
    w, d = W[L], W[L]["mode"]
    s = Svg(640, 300, d["desc"])
    s.text(200, 16, d["t"], size=11, bold=True)
    X = lambda n: 62 + n * 296 / 1300.0
    Y = lambda v: 236 - (v + 30) * 196 / 270.0
    s.line(X(0), Y(0), X(1300), Y(0), color="muted")
    s.line(X(0), Y(-30), X(0), Y(240), color="muted")
    for v in (0, 100, 200):
        s.text(X(0) - 6, Y(v) + 4, usd_m(L, v), size=9.5, color="muted", anchor="end")
        if v:
            s.line(X(0), Y(v), X(1300), Y(v), color="light", sw=0.8)
    for n in (0, 250, 650, 1300):
        s.text(X(n), Y(-30) + 14, th(L, n), size=9.5, color="muted")
    s.text(X(0), Y(-30) + 28, d["x"], size=9.5, color="muted", anchor="start")
    s.line(X(0), Y(0), X(1300), Y(130), color="green", sw=2.2)
    s.line(X(0), Y(-25), X(1300), Y(235), color="blue", sw=2.2)
    s.circle(X(250), Y(25), 4, tone="solid_dark")
    s.text(X(250) + 6, Y(25) + 16, d["cross"], size=9.5, bold=True, anchor="start")
    s.line(X(1300), Y(130), X(1300), Y(235), color="orange", sw=1.4, dash="3 2")
    s.text(X(1300) + 4, Y(235) + 4, usd_m(L, 235), size=10, bold=True, color="blue", anchor="start")
    s.text(X(1300) + 4, Y(130) + 4, usd_m(L, 130), size=10, bold=True, color="green", anchor="start")
    s.text(X(1300), Y(-30) + 28, d["lab1300"], size=9.5, color="orange", anchor="end", bold=True)
    s.legend(78, 40, [("solid_blue", d["own"]), ("solid_green", d["partner"])], size=9.5)
    s.box(404, 26, 228, 266, d["calc"], title=d["calc_t"], tone="white", size=9.5, align="start", valign="top")
    return s.render()


# ---------------------------------------------------------------------------------------------------------------- 12.2 M&A
def fig_ma(L):
    return _tree(L, "ma")


def ex_ma_tree(L):
    return _filled(L, "ma_c")


def ex_ma_modes(L):
    """Case: build, ally (license) or buy Fox, on the criteria of 7.4.1."""
    w, d = W[L], W[L]["mamodes"]
    s = Svg(640, 300, d["desc"])
    xs = [(110 + j * 176, 168) for j in range(3)]
    for (x, wd), (t, tone) in zip(xs, d["cols"]):
        s.box(x, 6, wd, 30, t, tone="solid_blue" if tone == "blue" else "solid_dark", size=10.5, bold=True)
    hs = [46, 30, 40, 30, 30]
    y = 42
    for (lab, cells), h in zip(d["rows"], hs):
        s.box(6, y, 98, h, lab, tone="grey", size=10, bold=True)
        last = lab == d["rows"][-1][0]
        for j, ((x, wd), t) in enumerate(zip(xs, cells)):
            s.box(x, y, wd, h, t, tone=d["vtones"][j] if last else "white", size=9.5, bold=last)
        y += h + 5
    s.box(6, y + 2, 630, 40, d["rule"], tone="grey", size=9.5)
    return s.render()


def ex_ma_price(L):
    """Case: a walk-away price for Fox from the first agreed price and the announced cost synergies, against the price paid."""
    w, d = W[L], W[L]["maprice"]
    s = Svg(640, 304, d["desc"])
    s.text(200, 16, d["t"], size=11, bold=True)
    base, k = 236, 180 / 33.0
    Y = lambda v: base - (v - 40) * k
    vals = [(40, 52.4, "grey", dec(L, 52.4)), (52.4, 72.2, "green", "+" + dec(L, 19.8)), (70.2, 72.2, "red", "−" + dec(L, 2.0)),
            (40, 70.2, "blue", dec(L, 70.2)), (40, 71.3, "orange", dec(L, 71.3))]
    for i, ((lo, hi, tone, val), lab) in enumerate(zip(vals, d["cols"])):
        x = 26 + i * 72
        c = TONE_C[tone]
        s.rect(x, Y(hi), 50, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.88)
        s.text(x + 25, Y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 25, base + 14, lab, size=9.5, color="muted")
        if 0 < i < 3:
            yy = Y(lo) if tone != "red" else Y(hi)
            s.line(x - 22, yy, x, yy, color="muted", dash="2 2")
    s.line(20, base, 386, base, color="muted")
    s.text(20, base - 4, "≈", size=12, color="muted", anchor="end")
    s.line(310, Y(70.2), 384, Y(70.2), color="blue", dash="3 3")
    s.arrow(380, Y(70.2) + 1, 380, Y(71.3) - 1, color="red", head="both", sw=1.3)
    s.text(386, Y(71.3) + 2, d["gap"], size=9.5, color="red", anchor="start", bold=True, valign="middle")
    s.text(26, 298, d["axis"], size=9, color="muted", anchor="start")
    s.box(452, 26, 182, 272, d["calc"], title=d["calc_t"], tone="white", size=9.5, align="start", valign="top")
    return s.render()


def ex_ma_after(L):
    """Case: the risks branch checked after closing."""
    w, d = W[L], W[L]["maafter"]
    s = Svg(640, 300, d["desc"])
    for i, (t, tone, b) in enumerate(d["boxes"]):
        x, y = 6 + (i % 2) * 316, 6 + (i // 2) * 116
        s.box(x, y, 308, 108, b, title=t, tone=tone, size=10, title_size=10.5)
    s.box(6, 240, 618, 54, d["verdict"], tone="grey", size=10, bold=True)
    return s.render()


# ---------------------------------------------------------------------------------------------------------------- 12.3 profitability
def fig_profit(L):
    return _tree(L, "profit")


def ex_profit_tree(L):
    return _filled(L, "profit_c")


def ex_profit_pax(L):
    """Case: Ryanair's profit as passengers × profit per passenger over three years (reported totals)."""
    w, d = W[L], W[L]["pax"]
    s = Svg(640, 300, d["desc"])
    xs = [176, 330, 484]
    for x, yl in zip(xs, d["years"]):
        s.text(x + 55, 16, yl, size=10, bold=True, color="muted")
    tones = [["grey", "grey", "grey"], ["blue", "red", "green"], ["blue", "red", "green"]]
    for r, (lab, vals, chg) in enumerate(d["rows"]):
        y = 44 + r * 66
        s.box(6, y, 150, 44, lab, tone="grey", size=10, bold=True)
        for j, (x, v) in enumerate(zip(xs, vals)):
            s.box(x, y, 110, 44, v, tone=tones[r][j] if r else "white", size=12, bold=True)
        for j, c in enumerate(chg):
            neg = c.startswith("−")
            s.pill(xs[j] + 110 + 22, y + 13, c, tone="red" if neg else "green", size=9.5, anchor="middle")
        if r < 2:
            s.text(81, y + 58, d["ops"][r], size=14, bold=True, color="muted")
    s.box(6, 238, 628, 56, d["note"], title=d["note_t"], tone="orange", size=9.5)
    return s.render()


def ex_profit_levers(L):
    """Case: Ryanair's levers, the node each moves and what it cost."""
    w, d = W[L], W[L]["levers"]
    s = Svg(640, 300, d["desc"])
    xs = [(6, 216), (228, 214), (448, 186)]
    y = _table(s, d["heads"], d["rows"], xs, 6, 32, gap=4, tone_col=2)
    s.box(6, y + 4, 628, 44, d["out"], tone="green", size=10)
    return s.render()


def ex_profit_dol(L):
    """Case: Ryanair's change in passengers and in profit, and the operating leverage it implies."""
    w, d = W[L], W[L]["dol"]
    s = Svg(640, 290, d["desc"])
    ax, k = 132, 3.4
    s.line(ax, 30, ax, 196, color="muted")
    for g, (yl, vol, prof) in enumerate(d["groups"]):
        y = 34 + g * 84
        s.text(6, y + 10, yl, size=10, bold=True, anchor="start")
        for j, (v, lab, tone) in enumerate([(vol, d["vol"], "grey"), (prof, d["prof"], "red" if prof < 0 else "green")]):
            yy = y + 20 + j * 26
            c = TONE_C[tone]
            x0 = ax if v >= 0 else ax + v * k
            s.rect(x0, yy, abs(v) * k, 20, fill=c, stroke=c, rx=2, opacity=0.88)
            t = ("+%d%%" % v) if v > 0 else ("−%d%%" % -v)
            if v * k > 150:
                s.text(ax + v * k - 6, yy + 14, t + " " + lab, size=10, bold=True, anchor="end", color="white")
            elif v >= 0:
                s.text(ax + v * k + 6, yy + 14, t + " " + lab, size=10, bold=True, anchor="start", color=tone if tone != "grey" else "fg")
            else:
                s.text(ax + 6, yy + 14, t + " " + lab, size=10, bold=True, anchor="start", color="red")
    s.box(386, 8, 248, 214, d["calc"], title=d["calc_t"], tone="white", size=9.5, align="start", valign="top")
    s.box(6, 232, 628, 50, d["note"], tone="orange", size=10)
    return s.render()


# ---------------------------------------------------------------------------------------------------------------- 12.4 growth
def fig_growth(L):
    return _tree(L, "growth")


def ex_growth_tree(L):
    return _filled(L, "growth_c")


def ex_growth_gap(L):
    """Case: Apple's services from fiscal 2016 to the 2020 goal: momentum, then weighted options (illustrative), and the result."""
    w, d = W[L], W[L]["gap"]
    s = Svg(640, 324, d["desc"])
    s.text(290, 16, d["t"], size=11, bold=True)
    base, k = 236, 186 / 56.0
    Y = lambda v: base - v * k
    for i, (lab, lo, hi, tone, val) in enumerate(d["cols"]):
        x = 30 + i * 84
        c = TONE_C[tone]
        s.rect(x, Y(hi), 56, (hi - lo) * k, fill=c, stroke=c, rx=2, opacity=0.9)
        s.text(x + 28, Y(hi) - 5, val, size=10.5, bold=True)
        s.text(x + 28, base + 14, lab, size=9.5, color="muted")
        if 0 < i < 5:
            s.line(x - 28, Y(lo), x, Y(lo), color="muted", dash="2 2")
    s.line(20, base, 540, base, color="muted")
    s.line(452, Y(48.6), 560, Y(48.6), color="red", dash="5 3", sw=1.4)
    s.text(634, Y(48.6) - 4, d["goal"], size=10, color="red", anchor="end", bold=True)
    s.line(20, Y(53.8), 560, Y(53.8), color="green", dash="2 2", sw=1.4)
    s.text(634, Y(53.8) - 3, d["actual"], size=9.5, color="green", anchor="end", bold=True)
    s.line(506, Y(35.6), 532, Y(35.6), color="orange", dash="2 2")
    s.arrow(524, Y(35.6) - 2, 524, Y(48.6) + 3, color="orange", sw=1.3)
    s.text(532, Y(42.1) + 2, d["gapl"], size=10, color="orange", anchor="start", bold=True)
    s.box(20, 270, 614, 48, d["calc"], tone="white", size=9.5)
    return s.render()


def ex_growth_ansoff(L):
    """Case: Apple's services options on the Ansoff matrix, sized and weighted (illustrative)."""
    w, d = W[L], W[L]["ansoff"]
    s = Svg(640, 300, d["desc"])
    s.matrix(92, 8, 316, 250, 2, 2, d["cells"], xticks=d["xt"], yticks=d["yt"], tones=[["orange", "dashed"], ["blue", "blue"]],
             titles=d["titles"], size=10)
    s.box(424, 8, 210, 284, d["calc"], title=d["calc_t"], tone="white", size=9.5, align="start", valign="top")
    return s.render()


def ex_growth_modes(L):
    """Case: Apple's new services and the mode each came by."""
    w, d = W[L], W[L]["gmodes"]
    s = Svg(640, 300, d["desc"])
    xs = [(6, 150), (162, 232), (400, 234)]
    y = _table(s, d["heads"], [(a, b, c, t) for a, b, c, t in d["rows"]], xs, 6, 40, gap=4, tone_col=1)
    s.box(6, y + 4, 628, 36, d["rule"], tone="grey", size=10, bold=True)
    return s.render()


# ---------------------------------------------------------------------------------------------------------------- 12.5 business models
def fig_bm(L):
    return _tree(L, "bm")


def ex_bm_tree(L):
    return _filled(L, "bm_c")


def ex_bm_ltv(L):
    """Case: lifetime value of a licence buyer and a subscriber at two churn rates (illustrative)."""
    w, d = W[L], W[L]["ltv"]
    s = Svg(640, 300, d["desc"])
    s.text(186, 16, d["t"], size=11, bold=True)
    s.legend(80, 38, [("grey", d["lic"]), ("solid_blue", d["sub"])], size=9.5)
    base, k = 246, 180 / 5600.0
    for g, (lab, lic, sub) in enumerate(d["groups"]):
        x = 46 + g * 160
        for j, (v, c) in enumerate([(lic, TONE_C["grey"]), (sub, C["blue"])]):
            s.rect(x + j * 56, base - v * k, 48, v * k, fill=c, stroke=c, rx=2, opacity=0.88)
            s.text(x + j * 56 + 24, base - v * k - 5, th(L, v), size=10.5, bold=True)
        s.text(x + 52, base + 14, lab, size=9.5, color="muted")
    s.line(30, base, 360, base, color="muted")
    s.box(376, 8, 258, 284, d["calc"], title=d["calc_t"], tone="white", size=9.5, align="start", valign="top")
    return s.render()


def ex_bm_dip(L):
    """Case: one customer's revenue to date under each model (illustrative), and Adobe's reported revenue through the switch."""
    w, d = W[L], W[L]["dip"]
    s = Svg(640, 300, d["desc"])
    s.text(154, 16, d["l_t"], size=10.5, bold=True)
    X = lambda t: 40 + t * 44
    Y = lambda v: 222 - v * 180 / 4000.0
    s.line(X(0), Y(0), X(6), Y(0), color="muted")
    s.line(X(0), Y(0), X(0), Y(4000), color="muted")
    for v in (0, 2000, 4000):
        s.text(X(0) - 5, Y(v) + 4, th(L, v), size=9, color="muted", anchor="end")
    for t in range(7):
        s.text(X(t), Y(0) + 14, str(t), size=9, color="muted")
    s.text(X(3), Y(0) + 27, d["yr"], size=9.5, color="muted")
    lic = [(0, 2600), (2, 2600), (2, 2900), (4, 2900), (4, 3200), (6, 3200)]
    pts = " ".join("%s,%s" % (X(a), Y(b)) for a, b in [(0, 0), (0, 2600)] + lic[1:])
    s.path("M" + pts.replace(" ", " L"), color=TONE_C["grey"], sw=2.4)
    s.line(X(0), Y(0), X(6), Y(3600), color="blue", sw=2.4)
    s.text(X(0) + 6, Y(2600) + 15, d["lic"], size=9.5, color="muted", anchor="start", bold=True)
    s.text(X(6) - 2, Y(3600) - 8, d["sub"], size=9.5, color="blue", anchor="end", bold=True)
    s.text(478, 16, d["r_t"], size=10.5, bold=True)
    base, k = 222, 172 / 7.5
    for i, (yr, v) in enumerate(zip(d["years"], d["vals"])):
        x = 340 + i * 42
        c = C["red"] if yr == "2013" else C["blue"]
        s.rect(x, base - v * k, 32, v * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(x + 16, base - v * k - 4, dec(L, v, 2), size=9, bold=True)
        s.text(x + 16, base + 13, yr, size=9, color="muted")
    s.line(334, base, 636, base, color="muted")
    s.text(340 + 2 * 42 + 16, base - 4.06 * k - 18, d["down"], size=10, bold=True, color="red")
    s.arrow(340 + 2 * 42 + 34, base - 4.4 * k - 30, 340 + 6 * 42 + 4, base - 7.3 * k + 2, color="green", sw=1.3)
    s.text(500, base - 6.3 * k - 22, d["up"], size=10, bold=True, color="green", anchor="end")
    s.box(6, 256, 628, 38, d["note"], tone="orange", size=10)
    return s.render()


# ---------------------------------------------------------------------------------------------------------------- 12.6 operations
def fig_ops(L):
    return _tree(L, "ops")


def ex_ops_tree(L):
    return _filled(L, "ops_c")


def ex_ops_oee(L):
    """Case: an illustrative OEE cascade for the Model 3 line in spring 2018."""
    w, d = W[L], W[L]["oee"]
    s = Svg(640, 270, d["desc"])
    x0, Wd = 140, 250
    prev = 5000
    for i, (lab, v, loss, p) in enumerate(d["rows"]):
        y = 10 + i * 52
        bw = Wd * v / 5000
        s.text(x0 - 8, y + 19, lab, size=10.5, anchor="end", bold=True)
        s.rect(x0, y, bw, 32, fill=C["blue"] if i < 3 else C["green"], stroke="none", rx=3, opacity=0.88)
        s.text(x0 + 8, y + 20, "%s; %s" % (th(L, v), p), size=10.5, color="white", anchor="start", bold=True)
        if loss:
            lw = Wd * (prev - v) / 5000
            s.rect(x0 + bw, y, lw, 32, fill="red_s", stroke="red", rx=2, dash="3 2")
            s.text(x0 + Wd + 10, y + 20, loss, size=10, color="red", anchor="start")
        prev = v
    s.text(x0 + Wd + 10, 30, d["unit"], size=10, color="muted", anchor="start")
    s.box(6, 218, 628, 46, d["out"], tone="green", size=10)
    return s.render()


def ex_ops_ramp(L):
    """Case: Model 3 production per quarter as reported, the fixes, and an illustrative OEE before and after."""
    w, d = W[L], W[L]["ramp"]
    s = Svg(640, 300, d["desc"])
    s.text(200, 16, d["t"], size=11, bold=True)
    base, k = 252, 190 / 55000.0
    for i, (q, v) in enumerate(zip(d["q"], d["v"])):
        x = 24 + i * 72
        c = C["green"] if i >= 3 else C["blue"]
        s.rect(x, base - v * k, 46, max(v * k, 1.5), fill=c, stroke=c, rx=2, opacity=0.88)
        s.text(x + 23, base - v * k - 5, th(L, v), size=10, bold=True)
        s.text(x + 23, base + 14, q, size=9.5, color="muted")
    s.line(14, base, 384, base, color="muted")
    s.text(24 + 2 * 72 + 23, 92, d["ev1"], size=9, color="red", bold=True)
    s.line(24 + 2 * 72 + 23, 108, 24 + 2 * 72 + 23, base - 9766 * k - 18, color="red", dash="2 2")
    s.text(24 + 3 * 72 + 23, 52, d["ev2"], size=9, color="green", bold=True)
    s.line(24 + 3 * 72 + 23, 68, 24 + 3 * 72 + 23, base - 28578 * k - 18, color="green", dash="2 2")
    s.box(400, 26, 234, 268, d["calc"], title=d["calc_t"], tone="white", size=9.5, align="start", valign="top")
    return s.render()


# ---------------------------------------------------------------------------------------------------------------- 12.7 launch
def fig_launch(L):
    return _tree(L, "launch")


def ex_launch_tree(L):
    return _filled(L, "launch_c")


def ex_launch_mvp(L):
    """Case: Dropbox's first build, measure, learn loop with a video as the MVP."""
    w, d = W[L], W[L]["mvp"]
    s = Svg(640, 300, d["desc"])
    hs = [(6, 62, "orange"), (76, 66, "blue"), (150, 96, "white")]
    for (t, b), (y, h, tone) in zip(d["boxes"], hs):
        s.box(6, y, 290, h, b, title=t, tone=tone, size=9.5, title_size=10, align="start" if tone == "white" else "middle")
    pos = [(318, 6), (484, 90), (318, 174)]
    for (t, b), (x, y), tone in zip(d["loop"], pos, ["blue", "blue", "green"]):
        s.box(x, y, 150, 70, b, title=t, tone=tone, size=9.5, title_size=10.5)
    s.arrow(469, 40, 550, 88, color="fg", sw=1.5, curve=-14)
    s.arrow(550, 162, 470, 206, color="fg", sw=1.5, curve=-14)
    s.arrow(393, 172, 393, 78, color="fg", sw=1.5)
    s.text(400, 120, d["next"], size=9.5, color="muted", anchor="start")
    s.box(6, 256, 628, 38, d["note"], tone="grey", size=10, bold=True)
    return s.render()


def ex_launch_cac(L):
    """Case: Dropbox's cost to win a paying customer by search ads and by referral, against the price."""
    w, d = W[L], W[L]["cac"]
    s = Svg(640, 290, d["desc"])
    s.text(320, 16, d["t"], size=11, bold=True)
    x0, k = 206, 330 / 400.0
    for i, (lab, lo, hi, tone) in enumerate(d["rows"]):
        y = 34 + i * 40
        c = TONE_C[tone]
        s.text(x0 - 8, y + 15, lab, size=10, anchor="end", bold=True)
        s.rect(x0, y, lo * k, 26, fill=c, stroke=c, rx=2, opacity=0.88)
        if hi:
            s.rect(x0 + lo * k, y, (hi - lo) * k, 26, fill="red_s", stroke=c, rx=2, dash="3 2")
            s.text(x0 + hi * k + 6, y + 17, d["rng"], size=10, bold=True, anchor="start", color="red")
        elif tone == "green":
            s.text(x0 + lo * k + 8, y + 17, d["ill"], size=10, anchor="start", color="green", bold=True)
        else:
            s.text(x0 + lo * k + 6, y + 17, ("$%d" % lo) if L == "en" else ("%d $" % lo), size=10, bold=True, anchor="start", color="blue")
    for v in (0, 100, 200, 300, 400):
        s.text(x0 + v * k, 168, ("$%d" % v) if L == "en" else ("%d $" % v), size=9, color="muted")
    s.line(x0, 30, x0, 156, color="muted")
    s.box(6, 182, 628, 102, d["calc"], tone="white", size=10, align="start")
    return s.render()


def ex_launch_som(L):
    """Case: Dropbox's users and payers at its 2018 listing: plan on the payers."""
    w, d = W[L], W[L]["som"]
    s = Svg(640, 290, d["desc"])
    s.rect(6, 6, 330, 278, fill="grey", stroke="line", rx=10)
    s.text(16, 26, d["outer"], size=10.5, anchor="start", bold=True)
    s.rect(22, 44, 298, 224, fill="blue_s", stroke="blue", rx=10)
    s.text(34, 64, d["mid"], size=10.5, anchor="start", bold=True, color="blue")
    s.box(40, 84, 262, 166, d["inner"], tone="green", size=13)
    s.box(352, 6, 282, 278, d["calc"], title=d["calc_t"], tone="white", size=10, align="start", valign="top")
    return s.render()


# ---------------------------------------------------------------------------------------------------------------- 12.8 turnaround
def fig_turn(L):
    return _tree(L, "turn")


def ex_turn_tree(L):
    return _filled(L, "turn_c")


def ex_turn_gap(L):
    """Case: Starbucks' net earnings and store count, fiscal 2006 to 2010 (reported, rounded)."""
    w, d = W[L], W[L]["tgap"]
    s = Svg(640, 300, d["desc"])
    s.text(190, 16, d["t"], size=11, bold=True)
    base, k = 236, 170 / 1000.0
    for i, (yr, v, st) in enumerate(zip(d["yrs"], d["vals"], d["stores"])):
        x = 62 + i * 64
        c = C["red"] if yr in ("2008", "2009") else (C["green"] if yr == "2010" else C["blue"])
        s.rect(x, base - v * k, 46, v * k, fill=c, stroke=c, rx=2, opacity=0.88)
        s.text(x + 23, base - v * k - 5, usd_m(L, v), size=10, bold=True)
        s.text(x + 23, base + 14, yr, size=10, color="muted")
        s.text(x + 23, base + 30, st, size=9.5, color="fg", bold=True)
    s.text(56, base + 30, d["st_l"], size=9.5, color="muted", anchor="end")
    s.line(52, base, 382, base, color="muted")
    s.text(62 + 2 * 64 + 23, 100, d["ev1"], size=9, color="orange", bold=True)
    s.line(62 + 2 * 64 + 23, 116, 62 + 2 * 64 + 23, base - 316 * k - 18, color="orange", dash="2 2")
    s.text(62 + 3 * 64 + 10, 34, d["ev2"], size=9, color="red", bold=True)
    s.line(62 + 3 * 64 + 23, 50, 62 + 3 * 64 + 23, base - 391 * k - 18, color="red", dash="2 2")
    s.box(392, 26, 242, 268, d["box"], title=d["box_t"], tone="white", size=9.5, align="start", valign="top")
    return s.render()


def ex_turn_7s(L):
    """Case: the 7S applied to Starbucks in 2007."""
    w, d = W[L], W[L]["s7"]
    s = Svg(640, 304, d["desc"])
    b = d["boxes"]
    pos = [(6, 6), (218, 6), (430, 6), (170, 86), (6, 166), (218, 166), (430, 166)]
    for (t, tone, txt), (x, y) in zip(b, pos):
        wd = 300 if t in ("Shared values", "Valores compartidos") else 204
        s.box(x, y, wd, 72, txt, title=t, tone=tone, size=9.5, title_size=10.5)
    s.legend(486, 112, [(t, l) for t, l in d["leg"][:1]], size=9.5)
    s.legend(486, 130, [(t, l) for t, l in d["leg"][1:2]], size=9.5)
    s.legend(486, 148, [(t, l) for t, l in d["leg"][2:]], size=9.5)
    s.box(6, 246, 628, 52, d["verdict"], tone="grey", size=10, bold=True)
    return s.render()


def ex_turn_fix(L):
    """Case: Starbucks' decisions of 2008 by the cause they treat, with the KPI that tracks each."""
    w, d = W[L], W[L]["tfix"]
    s = Svg(640, 300, d["desc"])
    xs = [(6, 140), (152, 300), (458, 176)]
    y = _table(s, d["heads"], d["rows"], xs, 6, 40, gap=4)
    s.box(6, y + 4, 628, 34, d["out"], tone="green", size=10.5)
    return s.render()
