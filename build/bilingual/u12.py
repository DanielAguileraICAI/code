"""Unit 12, case templates: each template drawn without a company (the framework) and filled with one well-known case, in English (L="en")
or Spanish (L="es"). Cases: Starbucks in China (market entry), Disney and 21st Century Fox (M&A), Ryanair 2013-2015 (profitability),
Apple's services 2016-2020 (growth), Adobe Creative Cloud (business models), Tesla's Model 3 ramp (operations), Dropbox (launch),
Starbucks 2007-2010 (a plan that is not delivering) and the course's McDonald's case for reading the exhibits (12.9, moved
from unit 1). Dates, deal values and reported results are public figures, rounded; per-store,
per-region, momentum, option sizes, churn, OEE rates and thresholds are illustrative and the slides say so."""
import re

from svg import Svg as _Svg, C, text_width, wrap
from bilingual.common import rows as _rows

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


def usd(L, v):
    """$87,400 in English, 87.400 $ in Spanish; a typographic minus."""
    sg = "−" if v < 0 else ""
    return sg + ("$" + th(L, abs(v)) if L == "en" else th(L, abs(v)) + " $")


def usd_m(L, v):
    """$235m in English, 235 M$ in Spanish; a typographic minus."""
    sg = "−" if v < 0 else ""
    return sg + (th(L, abs(v)) + " M$" if L == "es" else "$" + th(L, abs(v)) + "m")


TONE_C = {"grey": "#8a95a8", "light": "#c3ccd9", "blue": C["blue"], "green": C["green"], "orange": C["orange"], "red": C["red"]}

W = {
    "en": dict(
        h_branch="Branch: the question to answer", h_tool="Course tool", h_num="Number to compute",
        h_br="Branch", h_ver="Verdict", dec="Decision", dec_rule="Decision rule",
        # ---------------------------------------------------------------- 12.1 market entry
        entry=dict(
            root="Should X enter market Y, and how?",
            rows=[("Is the market attractive?", "size, growth, the rules of the game", "market sizing, life cycle, PESTEL",
                   "market € = units × price; growth % a year"),
                  ("Who competes, how will they react?", "rivals, their response, substitutes", "five forces, strategic groups",
                   "top-3 share; our price against theirs"),
                  ("Can we win there?", "what travels, what we lack, distance", "VRIO, CAGE distance",
                   "capability gaps; distance on each axis"),
                  ("Does it pay?", "margin, fixed costs, time to profit", "break-even, payback and NPV",
                   "break-even share = fixed / (unit contribution × units)"),
                  ("Which way in?", "export, license, ally, buy or build", "entry modes, build, ally or buy",
                   "break-even share per mode; control kept"),
                  ("What could stop it?", "country, barriers, rivals' reaction", "PESTEL, SWOT", "payback at half the planned share")],
            rule="Enter if the share you can win by year 3 beats the break-even share of a mode you can carry; run a pilot first if the gap is thin.",
            desc="Description: the market-entry template: the question on the left, six branches (market, competition, fit, economics, entry mode, "
                 "risks), each with its course tool and the number to compute, and the decision rule at the bottom."),
        entry_risk=dict(
            t="A mature store's profit a year under each shock ($, illustrative)",
            base_l="Base case", base_s="450 drinks a day at $4.50", base=87400,
            rows=[("Price −10%", "$4.05 a drink", 14500), ("Drinks −10%", "405 a day", 43660), ("Fixed costs +10%", "rent and staff", 52400)],
            zero_t="What takes the profit to zero:", zero=["price −12%", "drinks −20%", "fixed costs +25%"],
            note="A price war is the risk to test first: a 10% price cut costs a store more than 10% fewer drinks, because it removes margin on "
                 "every drink sold.",
            desc="Description: yearly profit of one mature Starbucks store in China, illustrative: 87,400 dollars in the base case; 14,500 with "
                 "prices 10 percent lower, 43,660 with 10 percent fewer drinks, 52,400 with fixed costs 10 percent higher; profit reaches zero with "
                 "a 12 percent price cut, 20 percent fewer drinks or fixed costs 25 percent higher."),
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
            rows=[("Why buy, not build or ally?", "the goal: content, capabilities, customers", "build, ally or buy, Ansoff",
                   "time and cost to build it instead"),
                  ("What is it worth on its own?", "the target's market and results", "five forces, BCG/GE, NPV",
                   "EBITDA × multiple; share price before the bid"),
                  ("Which synergies?", "cost and revenue gains from combining", "value chain overlap, synergies",
                   "PV = yearly synergy after tax / discount rate"),
                  ("What is the most we can pay?", "walk-away price, premium, funding", "synergy bridge, NPV",
                   "max = standalone + PV synergies − integration"),
                  ("What could break it?", "regulators, funding, integration, rivals", "7S, Lewin, five forces",
                   "share of synergies the premium uses")],
            rule="Buy only if the price stays below standalone value + PV of synergies − integration costs, with a plan for who integrates what; "
                 "otherwise walk away.",
            desc="Description: the M&A template: the question on the left, five branches (why buy, standalone value, synergies, walk-away price, "
                 "risks), each with its course tool and number, and the decision rule at the bottom."),
        ma_syn=dict(
            chain=[("Cost savings announced", "**$2bn** a year"), ("After tax", "× (1 − 21%) = **$1.58bn** a year"),
                   ("Present value", "÷ 8% (illustrative) = **$19.8bn**")],
            rev_h="Revenue synergies: larger, slower, less certain", cost_h="Cost synergies: the ones to price",
            rev=[("Disney+", "Fox's films and series, The Simpsons among them, in the library at launch"),
                 ("Hulu", "Fox's 30% took Disney to 60%, and then to control"),
                 ("Star India", "Hotstar, a large streaming service in India")],
            cost=("Overlaps", "two film studios, marketing, distribution and head-office functions merged"),
            axis_l="less certain, slower", axis_r="more certain, quicker",
            note="Price the deal on the cost synergies, the fairly certain kind; the revenue synergies are the upside, yet at $71.3bn they had "
                 "to cover the last $1.1bn.",
            desc="Description: Disney's announced cost savings of 2 billion dollars a year, 1.58 after tax, worth 19.8 billion at an illustrative "
                 "8 percent; the revenue synergies, Fox titles on Disney+, control of Hulu and Star India's Hotstar, placed as larger but less "
                 "certain."),
        mamodes=dict(
            cols=[("Build", "grey"), ("Ally: license content", "grey"), ("Buy Fox", "blue")],
            rows=[("What it gives", ["new films and series of its own", "rights to other studios' titles", "Fox's studios, FX, Nat Geo, Star India, Hulu stake"]),
                  ("Speed", ["decades to match a library", "fast", "at closing (2019)"]),
                  ("Control", ["full", "low: owners kept titles for their own services", "full"]),
                  ("Cost", ["billions a year, spread over time", "fees every year", "$71.3bn up front"]),
                  ("Verdict", ["too slow for 2019", "a door that was closing", "the only route in time"])],
            vtones=["red", "orange", "green"],
            rule="The rule of build, ally or buy: buy when speed and control matter more than cost and a target exists; Disney itself had stopped licensing its films to Netflix.",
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
            rows=[("Is it us or the industry?", "do rivals' margins fall too?", "benchmarking, five forces, life cycle",
                   "our margin and share against the closest rival's"),
                  ("Which revenue driver fell?", "customers × frequency × spend", "profit tree", "change in each driver and its € effect"),
                  ("Which cost driver rose?", "variable per unit, fixed in total", "value chain, cost drivers, DOL",
                   "cost per unit; DOL = contribution / profit"),
                  ("Which levers fit our strategy?", "levers for a differentiator or a cost leader", "generic strategies, Bowman",
                   "volume a price cut needs: m / (m − cut) − 1"),
                  ("Can we buy scale?", "merge or acquire to cut costs", "M&A template, synergies", "cost synergies as % of the profit gap")],
            rule="Act on the node that moved with two or three levers that fit how the company competes, each with its € effect; never cut costs "
                 "to cure a revenue problem.",
            desc="Description: the profitability template: the question on the left, five branches (us or the industry, revenue, costs, levers "
                 "that fit, buying scale), each with its course tool and number, and the decision rule at the bottom."),
        profit_peer=dict(
            t="Change in profit, 2014 financial year (reported)",
            rows=[("easyJet", 22, "£478m → £581m, before tax, year to September"), ("Ryanair", -8, "€569m → €523m, after tax, year to March")],
            box_t="The verdict",
            box="The same short-haul market, the same fuel prices: the closest rival earned **record profits** while Ryanair's fell.\n\n"
                "The cause was **inside Ryanair**: a company fix, not a strategic retreat.\n\n"
                "Benchmark the gap: allocated seats, main airports, fewer fees.",
            note="Had easyJet's profit fallen too, the cause would have been the industry, fuel, fares or a new rival: one comparison tells which "
                 "case this is.",
            desc="Description: change in profit in the 2014 financial year: easyJet plus 22 percent, from 478 to 581 million pounds before tax; "
                 "Ryanair minus 8 percent, from 569 to 523 million euros after tax."),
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
            note="The same leverage cut both ways: in 2014 a small fall in fares turned 3% more passengers into 8% less profit.",
            desc="Description: Ryanair's change in passengers and in profit: plus 3 percent passengers and minus 8 percent profit in the year to "
                 "March 2014, plus 11 percent passengers and plus 66 percent profit in the year to March 2015; a degree of operating leverage near 6."),
        # ---------------------------------------------------------------- 12.4 growth
        growth=dict(
            root="How do we grow from €A to €B?",
            rows=[("How big is the growth gap?", "target against where momentum leads", "SMART objectives", "gap = target − base × (1 + g)ⁿ"),
                  ("Where can we grow?", "same or new products, same or new markets", "Ansoff, market sizing", "each option: € × probability"),
                  ("Which businesses get the money?", "where position and returns are best", "BCG, McKinsey/GE",
                   "market growth, relative share, margin"),
                  ("How do we grow?", "organic, alliance or acquisition", "build, ally or buy, entry modes", "cost, time to revenue, control"),
                  ("Can we do it?", "capabilities, parenting fit, funding", "VRIO, parenting, NPV", "capex and NPV per option")],
            rule="Add risk-weighted options, safest first, until they cover the gap; enter diversification only with a capability link, and keep "
                 "a plan B for the largest option.",
            desc="Description: the growth template: the question on the left, five branches (the gap, where to grow, which businesses, how, "
                 "feasibility), each with its course tool and number, and the decision rule at the bottom."),
        growth_fund=dict(
            l_t="Apple, fiscal 2020 (reported)",
            bars=[("Net sales: $274.5bn", 220.7, 53.8), ("Gross profit: $105.0bn", 69.5, 35.5)],
            prod="products", serv="services", rate="gross margin rate: products 31.5%, services 66.0%",
            r_t="Growth a year, fiscal 2016 to 2020",
            growth=[("iPhone", 0.2, "$136.7bn → $137.8bn"), ("Services", 22, "$24.3bn → $53.8bn")],
            note="Services grow fast at twice the margin: they get the money. The flat iPhone, still the largest business, is the cash cow that "
                 "funds them and the base they sell to.",
            desc="Description: Apple in fiscal 2020: net sales of 274.5 billion dollars, 220.7 from products and 53.8 from services, 20 percent; "
                 "gross profit of 105.0 billion, 69.5 from products and 35.5 from services, 34 percent; from 2016 to 2020 the iPhone grew 0.2 "
                 "percent a year and services 22 percent."),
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
            rule="The rule of build, ally or buy: buy what you need fast, ally for what you cannot do alone, build what you must control.",
            desc="Description: Apple's new services and the mode each came by: Apple Music through the purchase of Beats, Apple TV+ and "
                 "iCloud built in-house, the Apple Card and Apple Arcade through partners."),
        # ---------------------------------------------------------------- 12.5 business models
        bm=dict(
            root="Model A or model B?",
            rows=[("How does each make money?", "who pays, for what, how often", "Canvas, DBM grid", "revenue per customer per year"),
                  ("What does each cost?", "acquisition, cost to serve, platform", "unit economics, DOL",
                   "CAC; contribution per customer; fixed costs"),
                  ("What is a customer worth?", "how long customers stay and pay", "unit economics", "LTV = yearly contribution / churn; LTV/CAC"),
                  ("How big must it get, how risky?", "break-even base, transition dip, rivals", "break-even, platforms",
                   "break-even customers = fixed / contribution"),
                  ("Which fits how we compete?", "strategy, resources, switching costs", "generic strategies, VRIO",
                   "capabilities to build, and their cost")],
            rule="Choose the model with the better LTV/CAC that the company can fund through the transition, after stressing churn, its key assumption.",
            desc="Description: the business-model template: the question on the left, five branches (revenue, cost, lifetime value, scale and "
                 "risk, fit), each with its course tool and number, and the decision rule at the bottom."),
        bm_fit=dict(
            left="← one-off sale", right="subscription →", ev_h="Adobe's design software", marker="Adobe",
            rows=[("How often it is used", "rarely, for one job", "every day, all year", 0.9,
                   "designers and agencies work in Photoshop and Illustrator daily"),
                  ("Cost of switching", "easy to swap", "files, skills, habits", 0.85, "files, training and workflows are built on Adobe's formats"),
                  ("Pace of improvement", "finished when sold", "improves all the time", 0.8, "updates and cloud storage come with the monthly fee"),
                  ("Paying for each version", "users buy each upgrade", "users skip or copy", 0.85,
                   "many skipped paid upgrades; pirated copies were common")],
            note="All four point to subscription, so the fit holds; the decision still rests on churn staying low and on funding the dip of "
                 "fiscal 2013.",
            desc="Description: four conditions that favour a subscription over a one-off sale, how often the product is used, the cost of "
                 "switching, the pace of improvement and how users pay for versions, with Adobe's design software placed near the subscription "
                 "end of each."),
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
            rows=[("How much demand must we serve?", "orders, peaks, backlog", "profit tree, market sizing", "units per period; peak against average"),
                  ("Can we buy better?", "suppliers: how many, how powerful", "supplier power, make or buy", "share of cost of sales per input"),
                  ("Where does production lose capacity?", "stops, slow cycles, scrap", "value chain, cost drivers",
                   "OEE = availability × performance × quality"),
                  ("How do goods reach the customer?", "storage, transport, last mile", "transaction costs, value chain",
                   "cost per delivery; stock days; damage %"),
                  ("Is service good enough?", "lead time, defects, claims", "BSC process KPIs", "lead time; fill rate; claims per 100")],
            rule="Relieve the bottleneck and raise the OEE before buying capacity; invest only when hidden capacity cannot close the gap, and test the NPV.",
            desc="Description: the operations template: the question on the left, five branches following the flow (demand, supply, production, "
                 "distribution, service), each with its course tool and number, and the decision rule at the bottom."),
        ops_demand=dict(
            t="Model 3: reservations against cars built (reported)",
            res="325,000 reservations in the first week (2016)",
            q=[("Q3 2017", 260), ("Q4 2017", 2425), ("Q1 2018", 9766), ("Q2 2018", 28578), ("Q3 2018", 53239)],
            built="94,268 built from Q3 2017 to Q3 2018: 29%",
            w_t="Cars a week",
            week=[("promised for end-2017", 5000, "grey", "5,000"), ("built in Q4 2017", 187, "red", "about 190"),
                  ("built in Q3 2018", 4095, "blue", "about 4,100")],
            note="With the market waiting, every car not built was revenue delayed: the constraint was supply, so the case turns to production, "
                 "where the flow stopped.",
            desc="Description: 325,000 Model 3 reservations in the first week against 94,268 cars built from the third quarter of 2017 to the "
                 "third of 2018, 29 percent; 5,000 cars a week promised for the end of 2017 against about 190 built in its last quarter and about "
                 "4,100 in the third quarter of 2018."),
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
            rows=[("Who has the problem?", "the pain, today's fix, willingness to pay", "Lean Canvas", "% of interviews with the problem; WTP"),
                  ("Is the market big enough?", "TAM, SAM, SOM", "market sizing", "SOM in € by year 3"),
                  ("Why would customers pick us?", "the edge against substitutes", "ERRC, generic strategies", "price against substitutes; € saved"),
                  ("Do the unit economics work?", "CAC, LTV, break-even, cash", "unit economics, break-even", "break-even customers; months of runway"),
                  ("How do we reach first customers?", "first segment, channel, partners", "Canvas channels", "CAC per channel"),
                  ("How do we test it cheaply?", "the riskiest assumption first", "Lean Startup", "MVP metric against a set threshold")],
            rule="Launch at scale only when the SOM clears the break-even customers and the MVP clears a threshold fixed before the test: persevere, "
                 "iterate or pivot.",
            desc="Description: the launch template: the question on the left, six branches (problem, market size, edge, unit economics, first "
                 "customers, test), each with its course tool and number, and the decision rule at the bottom."),
        launch_edge=dict(
            factors=["free to\nstart", "nothing to\ncarry", "syncs by\nitself", "sharing", "file\nhistory", "storage\nspace"],
            lines=[("USB stick", [2, 1, 1, 2, 1, 4], "grey"), ("email to yourself", [5, 4, 1, 3, 2, 1], "orange"),
                   ("Dropbox", [5, 5, 5, 4, 4, 2], "blue")],
            lo="low", hi="high",
            errc=[("Eliminate", "a device to carry and forget"), ("Raise", "sharing and file history"),
                  ("Reduce", "free space: 2 GB, more for a fee"), ("Create", "a folder that syncs itself on every computer")],
            note="Uniqueness, not price: the edge is the work customers no longer do, and the free tier makes trying it cost nothing "
                 "(scores illustrative).",
            desc="Description: a value curve of Dropbox against a USB stick and emailing files to oneself on six factors, free to start, "
                 "nothing to carry, syncing by itself, sharing, file history and storage space, with illustrative scores, and the ERRC grid it "
                 "implies."),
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
            rows=[("Where is the gap?", "actual against plan, unit by unit", "reading the exhibits", "attainment = actual / plan; margin by unit"),
                  ("Strategy or execution?", "fit with the market; structure, systems, people", "formulation × implementation matrix, five forces, 7S",
                   "price and share against rivals; lead time, turnover"),
                  ("What do we fix?", "change, repair or exit", "Lewin, entry modes, exit", "cost of exit against cost of staying"),
                  ("How will the board know?", "KPIs, targets, a kill rule", "control systems, BSC", "5 to 8 KPIs with targets and dates"),
                  ("What does the CEO propose?", "diagnosis and three dated decisions", "the integrating question", "a revised target with its arithmetic")],
            rule="Separate strategy from execution before deciding: change what does not fit, repair what is badly run, exit what cannot be saved, "
                 "and tie each decision to a KPI.",
            desc="Description: the turnaround template: the question on the left, five branches (the gap, strategy or execution, the fix, "
                 "control, the CEO's proposal), each with its course tool and number, and the decision rule at the bottom."),
        turn_plan=dict(
            diag="Diagnosis: a sound strategy, a plan that outran it, an experience diluted: the trouble quadrant.",
            cols=["Jan–Mar 2008", "Apr–Jun 2008", "Jul–Sep 2008", "Oct–Dec 2008"],
            lanes=[("Change", "the strategy", "grey"), ("Repair", "the execution", "blue"), ("Exit", "what cannot be saved", "red")],
            keep="No change: the premium coffee experience and the third place stay",
            repair=[(0, "Feb: 7,100 stores closed an afternoon to retrain baristas"), (1, "Apr: Pike Place Roast, ground in the store"),
                    (3, "Oct: 10,000 store managers gathered in New Orleans")],
            repair_all="Through 2008: lower espresso machines, the barista in view; a loyalty card",
            exits=[(0, 1, "Jan: far fewer new US stores"), (2, 2, "Jul: close 600 US stores and 61 of the 84 in Australia")],
            res_t="Result", res="Net earnings: **$316m** in 2008, a record **$946m** in 2010",
            desc="Description: Starbucks' 2008 decisions as the chief executive's proposal, on a timeline: the strategy kept; execution repaired "
                 "with retraining in February, Pike Place Roast in April, new machines and a loyalty card, and a managers' conference in October; "
                 "exits with fewer openings in January and 600 US and 61 Australian closures in July; net earnings from 316 million dollars in "
                 "2008 to a record 946 million in 2010."),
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
            verdict="A sound strategy executed badly, the trouble quadrant, with a plan that stretched the organisation: repair the "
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
    h_branch="Rama: la pregunta que responder", h_tool="Herramienta del curso", h_num="Cifra que calcular",
    h_br="Rama", h_ver="Veredicto", dec="Decisión", dec_rule="Regla de decisión",
    entry=dict(
        root="¿Debe X entrar en el mercado Y, y cómo?",
        rows=[("¿Es atractivo el mercado?", "tamaño, crecimiento, reglas del juego", "tamaño de mercado, ciclo de vida, PESTEL",
               "mercado € = unidades × precio; crecimiento % anual"),
              ("¿Quién compite y cómo responde?", "rivales, su respuesta, sustitutivos", "cinco fuerzas, grupos estratégicos",
               "cuota de los 3 primeros; nuestro precio frente al suyo"),
              ("¿Podemos ganar allí?", "qué viaja, qué nos falta, a qué distancia", "VRIO, distancia CAGE",
               "carencias de capacidades; distancia en cada eje"),
              ("¿Compensa?", "margen, costes fijos y plazo", "punto muerto, plazo de recuperación y VAN",
               "cuota de equilibrio = fijos / (contribución × unidades)"),
              ("¿Cómo entrar?", "exportar, licenciar, aliarse o invertir", "modos de entrada, crear, aliarse o comprar",
               "cuota de equilibrio por modo; control que se conserva"),
              ("¿Qué podría frenarlo?", "país, barreras, reacción de los rivales", "PESTEL, DAFO", "recuperación con la mitad de la cuota prevista")],
        rule="Entra si la cuota que puedes ganar en el año 3 supera la cuota de equilibrio de un modo que puedas sostener; si el margen es "
             "estrecho, empieza con un piloto.",
        desc="Descripción: la plantilla de entrada en un mercado: la pregunta a la izquierda, seis ramas (mercado, competencia, encaje, "
             "economía, modo de entrada, riesgos), cada una con su herramienta y la cifra que calcular, y la regla de decisión abajo."),
    entry_risk=dict(
        t="Beneficio anual de una tienda madura ante cada golpe ($, ilustrativo)",
        base_l="Caso base", base_s="450 bebidas al día a 4,50 $", base=87400,
        rows=[("Precio −10%", "4,05 $ la bebida", 14500), ("Bebidas −10%", "405 al día", 43660), ("Costes fijos +10%", "alquiler y personal", 52400)],
        zero_t="Lo que lleva el beneficio a cero:", zero=["precio −12%", "bebidas −20%", "costes fijos +25%"],
        note="La guerra de precios es el riesgo que hay que probar primero: bajar el precio un 10% le cuesta a la tienda más que vender un 10% "
             "menos, porque quita margen a cada bebida vendida.",
        desc="Descripción: beneficio anual de una tienda madura de Starbucks en China, ilustrativo: 87.400 dólares en el caso base; 14.500 con "
             "precios un 10 por ciento más bajos, 43.660 con un 10 por ciento menos de bebidas, 52.400 con costes fijos un 10 por ciento más "
             "altos; el beneficio llega a cero con una bajada de precio del 12 por ciento, un 20 por ciento menos de bebidas o unos fijos un 25 "
             "por ciento más altos."),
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
        rows=[("¿Comprar, y no crear ni aliarse?", "el objetivo: contenidos, capacidades, clientes", "crear, aliarse o comprar, Ansoff",
               "plazo y coste de crearlo nosotros"),
              ("¿Cuánto vale por sí sola?", "el mercado y los resultados de la empresa objetivo", "cinco fuerzas, BCG/GE, VAN",
               "EBITDA × múltiplo; cotización antes de la oferta"),
              ("¿Qué sinergias?", "ganancias de costes e ingresos al combinarse", "solapamiento en la cadena de valor, sinergias",
               "VA = sinergia anual tras impuestos / tasa de descuento"),
              ("¿Cuánto podemos pagar como máximo?", "precio máximo, prima, financiación", "puente de sinergias, VAN",
               "máximo = independiente + VA sinergias − integración"),
              ("¿Qué podría romperla?", "reguladores, financiación, integración, rivales", "7S, Lewin, cinco fuerzas",
               "parte de las sinergias que consume la prima")],
        rule="Compra solo si el precio queda por debajo del valor independiente + VA de las sinergias − costes de integración, con un plan de "
             "quién integra qué; si no, retírate.",
        desc="Descripción: la plantilla de fusiones y adquisiciones: la pregunta a la izquierda, cinco ramas (por qué comprar, valor "
             "independiente, sinergias, precio máximo, riesgos), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    ma_syn=dict(
        chain=[("Ahorros de costes anunciados", "**2.000 M$** al año"), ("Tras impuestos", "× (1 − 21%) = **1.580 M$** al año"),
               ("Valor actual", "÷ 8% (ilustrativo) = **19.800 M$**")],
        rev_h="Sinergias de ingresos: mayores, más lentas, menos seguras", cost_h="Sinergias de costes: las que se pagan",
        rev=[("Disney+", "las películas y series de Fox, Los Simpson entre ellas, en el catálogo desde el lanzamiento"),
             ("Hulu", "el 30% de Fox llevó a Disney al 60%, y después al control"),
             ("Star India", "Hotstar, un gran servicio de streaming en la India")],
        cost=("Solapamientos", "dos estudios de cine, marketing, distribución y funciones centrales fusionados"),
        axis_l="menos seguras, más lentas", axis_r="más seguras, más rápidas",
        note="Valora la operación con las sinergias de costes, las bastante seguras; las de ingresos son el potencial, pero a 71.300 M$ "
             "tuvieron que cubrir los últimos 1.100 M$.",
        desc="Descripción: los ahorros de costes anunciados por Disney, 2.000 millones de dólares al año, 1.580 tras impuestos, valen 19.800 "
             "millones al 8 por ciento ilustrativo; las sinergias de ingresos, títulos de Fox en Disney+, control de Hulu y Hotstar de Star "
             "India, aparecen como mayores pero menos seguras."),
    mamodes=dict(
        cols=[("Crear", "grey"), ("Aliarse: licenciar", "grey"), ("Comprar Fox", "blue")],
        rows=[("Qué aporta", ["películas y series propias nuevas", "derechos de títulos de otros estudios", "estudios de Fox, FX, Nat Geo, Star India, parte de Hulu"]),
              ("Rapidez", ["décadas para igualar un catálogo", "rápida", "al cierre (2019)"]),
              ("Control", ["total", "bajo: los dueños guardaban sus títulos para sus servicios", "total"]),
              ("Coste", ["miles de millones al año, repartidos", "derechos cada año", "71.300 M$ de una vez"]),
              ("Veredicto", ["demasiado lento para 2019", "una puerta que se cerraba", "la única vía a tiempo"])],
        vtones=["red", "orange", "green"],
        rule="La regla de crear, aliarse o comprar: comprar cuando la rapidez y el control pesan más que el coste y existe una empresa objetivo; la propia Disney "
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
        rows=[("¿Somos nosotros o el sector?", "¿caen también los márgenes de los rivales?", "benchmarking, cinco fuerzas, ciclo de vida",
               "nuestro margen y cuota frente a los del rival más cercano"),
              ("¿Qué inductor de ingresos cayó?", "clientes × frecuencia × gasto", "árbol de rentabilidad", "cambio de cada inductor y su efecto en €"),
              ("¿Qué inductor de costes subió?", "variables por unidad, fijos en total", "cadena de valor, inductores de coste, GAO",
               "coste por unidad; GAO = contribución / beneficio"),
              ("¿Qué palancas encajan con la estrategia?", "de diferenciador o de líder en costes", "estrategias genéricas, Bowman",
               "volumen que exige bajar precio: m / (m − bajada) − 1"),
              ("¿Podemos comprar escala?", "fusión o compra para bajar costes", "plantilla de M&A, sinergias",
               "sinergias de costes en % de la brecha de beneficio")],
        rule="Actúa sobre el nodo que se movió con dos o tres palancas que encajen con cómo compite la empresa, cada una con su efecto en €; "
             "nunca recortes costes para curar un problema de ingresos.",
        desc="Descripción: la plantilla de rentabilidad: la pregunta a la izquierda, cinco ramas (nosotros o el sector, ingresos, costes, "
             "palancas que encajan, comprar escala), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    profit_peer=dict(
        t="Variación del beneficio, ejercicio 2014 (publicado)",
        rows=[("easyJet", 22, "de 478 a 581 M£, antes de impuestos, ejercicio a septiembre"),
              ("Ryanair", -8, "de 569 a 523 M€, después de impuestos, ejercicio a marzo")],
        box_t="El veredicto",
        box="El mismo mercado de corto radio y el mismo combustible: el rival más cercano tuvo **beneficios récord** mientras el de "
            "Ryanair caía.\n\nLa causa estaba **dentro de Ryanair**: arreglar la empresa, no retirarse.\n\n"
            "Benchmarking de la diferencia: asiento asignado, aeropuertos principales, menos cargos.",
        note="Si el beneficio de easyJet también hubiera caído, la causa sería el sector, el combustible, las tarifas o un nuevo rival: una "
             "comparación dice qué caso es.",
        desc="Descripción: variación del beneficio en el ejercicio 2014: easyJet, más 22 por ciento, de 478 a 581 millones de libras antes de "
             "impuestos; Ryanair, menos 8 por ciento, de 569 a 523 millones de euros después de impuestos."),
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
        note="El mismo apalancamiento corta en los dos sentidos: en 2014 una pequeña bajada de tarifas convirtió un 3% más de pasajeros en un 8% menos de beneficio.",
        desc="Descripción: variación de pasajeros y de beneficio de Ryanair: más 3 por ciento de pasajeros y menos 8 por ciento de beneficio "
             "en el ejercicio a marzo de 2014; más 11 por ciento de pasajeros y más 66 por ciento de beneficio en el de 2015; un apalancamiento operativo cercano a 6."),
    growth=dict(
        root="¿Cómo crecemos de A € a B €?",
        rows=[("¿Cuánto mide la brecha?", "objetivo frente a donde lleva la inercia", "objetivos SMART", "brecha = objetivo − base × (1 + g)ⁿ"),
              ("¿Dónde podemos crecer?", "productos y mercados actuales o nuevos", "Ansoff, tamaño de mercado", "cada opción: € × probabilidad"),
              ("¿Qué negocios reciben el dinero?", "donde la posición y el rendimiento son mejores", "BCG, McKinsey/GE",
               "crecimiento del mercado, cuota relativa, margen"),
              ("¿Cómo crecemos?", "orgánico, alianza o adquisición", "crear, aliarse o comprar, modos de entrada",
               "coste, plazo hasta los ingresos, control"),
              ("¿Podemos hacerlo?", "capacidades, encaje con el centro, financiación", "VRIO, el centro, VAN",
               "inversión y VAN por opción")],
        rule="Suma opciones ponderadas por probabilidad, primero las más seguras, hasta cubrir la brecha; entra en diversificación solo con un "
             "vínculo de capacidades y ten un plan B para la opción mayor.",
        desc="Descripción: la plantilla de crecimiento: la pregunta a la izquierda, cinco ramas (la brecha, dónde crecer, qué negocios, cómo, "
             "viabilidad), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    growth_fund=dict(
        l_t="Apple, ejercicio 2020 (publicado)",
        bars=[("Ventas netas: 274.500 M$", 220.7, 53.8), ("Margen bruto: 105.000 M$", 69.5, 35.5)],
        prod="productos", serv="servicios", rate="tasa de margen bruto: productos 31,5%, servicios 66,0%",
        r_t="Crecimiento anual, ejercicios 2016 a 2020",
        growth=[("iPhone", 0.2, "de 136.700 a 137.800 M$"), ("Servicios", 22, "de 24.300 a 53.800 M$")],
        note="Los servicios crecen deprisa con el doble de margen: reciben el dinero. El iPhone, plano pero aún el mayor negocio, es la vaca "
             "lechera que los financia y la base a la que venden.",
        desc="Descripción: Apple en el ejercicio 2020: ventas netas de 274.500 millones de dólares, 220.700 de productos y 53.800 de "
             "servicios, el 20 por ciento; margen bruto de 105.000 millones, 69.500 de productos y 35.500 de servicios, el 34 por ciento; de "
             "2016 a 2020 el iPhone creció un 0,2 por ciento al año y los servicios un 22 por ciento."),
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
        rule="La regla de crear, aliarse o comprar: comprar lo que se necesita deprisa, aliarse para lo que no se puede hacer solo, crear lo que hay que controlar.",
        desc="Descripción: los servicios nuevos de Apple y el método de cada uno: Apple Music con la compra de Beats, Apple TV+ e iCloud con "
             "desarrollo propio, la Apple Card y Apple Arcade con socios."),
    bm=dict(
        root="¿Modelo A o modelo B?",
        rows=[("¿Cómo gana dinero cada uno?", "quién paga, por qué, con qué frecuencia", "lienzo, matriz DBM", "ingresos por cliente y año"),
              ("¿Cuánto cuesta cada uno?", "captación, coste de servir, plataforma", "economía unitaria, GAO",
               "CAC; contribución por cliente; costes fijos"),
              ("¿Cuánto vale un cliente?", "cuánto tiempo se queda y paga", "economía unitaria", "LTV = contribución anual / abandono; LTV/CAC"),
              ("¿Qué tamaño, con qué riesgo?", "base de equilibrio, bache de transición, rivales", "punto muerto, plataformas",
               "clientes de equilibrio = fijos / contribución"),
              ("¿Cuál encaja con cómo competimos?", "estrategia, recursos, costes de cambio", "estrategias genéricas, VRIO",
               "capacidades que crear y su coste")],
        rule="Elige el modelo con mejor LTV/CAC que la empresa pueda financiar durante la transición, después de estresar el abandono, su "
             "hipótesis clave.",
        desc="Descripción: la plantilla de modelos de negocio: la pregunta a la izquierda, cinco ramas (ingresos, costes, valor del cliente, "
             "escala y riesgo, encaje), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    bm_fit=dict(
        left="← venta única", right="suscripción →", ev_h="El software de diseño de Adobe", marker="Adobe",
        rows=[("Frecuencia de uso", "rara, para un trabajo", "a diario, todo el año", 0.9,
               "diseñadores y agencias trabajan cada día con Photoshop e Illustrator"),
              ("Coste de cambiar", "fácil de sustituir", "archivos, destrezas, hábitos", 0.85,
               "archivos, formación y flujos de trabajo se apoyan en sus formatos"),
              ("Ritmo de mejora", "terminado al venderse", "mejora sin parar", 0.8,
               "actualizaciones y almacenamiento en la nube llegan con la cuota"),
              ("Pago de cada versión", "se compra cada mejora", "se salta o se copia", 0.85,
               "muchos se saltaban mejoras de pago; las copias piratas abundaban")],
        note="Las cuatro apuntan a la suscripción, así que el encaje se cumple; la decisión sigue dependiendo de que el abandono sea bajo y "
             "de financiar el bache del ejercicio 2013.",
        desc="Descripción: cuatro condiciones que favorecen la suscripción frente a la venta única, la frecuencia de uso, el coste de cambiar, "
             "el ritmo de mejora y cómo se pagan las versiones, con el software de diseño de Adobe cerca del extremo de la suscripción en cada "
             "una."),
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
        rows=[("¿Cuánta demanda atendemos?", "pedidos, picos, pedidos pendientes", "árbol de rentabilidad, tamaño de mercado",
               "unidades por periodo; pico frente a media"),
              ("¿Podemos comprar mejor?", "proveedores: cuántos y con cuánto poder", "poder de proveedores, fabricar o comprar",
               "peso de cada insumo en el coste de ventas"),
              ("¿Dónde pierde capacidad la producción?", "paradas, ciclos lentos, defectos", "cadena de valor, inductores de coste",
               "OEE = disponibilidad × rendimiento × calidad"),
              ("¿Cómo llega el producto al cliente?", "almacén, transporte, última milla", "costes de transacción, cadena de valor",
               "coste por entrega; días de stock; % de daños"),
              ("¿Es suficiente el servicio?", "plazo de entrega, defectos, reclamaciones", "KPI de procesos del CMI",
               "plazo; tasa de servicio; reclamaciones por 100")],
        rule="Alivia el cuello de botella y sube el OEE antes de comprar capacidad; invierte solo si la capacidad oculta no cierra la brecha, y "
             "comprueba el VAN.",
        desc="Descripción: la plantilla de operaciones: la pregunta a la izquierda, cinco ramas que siguen el flujo (demanda, aprovisionamiento, "
             "producción, distribución, servicio), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    ops_demand=dict(
        t="Model 3: reservas frente a coches fabricados (publicado)",
        res="325.000 reservas en la primera semana (2016)",
        q=[("T3 2017", 260), ("T4 2017", 2425), ("T1 2018", 9766), ("T2 2018", 28578), ("T3 2018", 53239)],
        built="94.268 fabricados del T3 2017 al T3 2018: 29%",
        w_t="Coches por semana",
        week=[("prometidos para fin de 2017", 5000, "grey", "5.000"), ("fabricados en el T4 2017", 187, "red", "unos 190"),
              ("fabricados en el T3 2018", 4095, "blue", "unos 4.100")],
        note="Con el mercado esperando, cada coche sin fabricar era un ingreso aplazado: la restricción era la oferta, así que el caso pasa a "
             "la producción, donde se paraba el flujo.",
        desc="Descripción: 325.000 reservas del Model 3 en la primera semana frente a 94.268 coches fabricados del tercer trimestre de 2017 "
             "al tercero de 2018, el 29 por ciento; 5.000 coches por semana prometidos para finales de 2017 frente a unos 190 fabricados en "
             "su último trimestre y unos 4.100 en el tercer trimestre de 2018."),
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
        rows=[("¿Quién tiene el problema?", "el problema, la solución actual, la DAP", "Lean Canvas", "% de entrevistas con el problema; DAP"),
              ("¿Es el mercado bastante grande?", "TAM, SAM, SOM", "tamaño de mercado", "SOM en € en el año 3"),
              ("¿Por qué nos elegirían?", "la ventaja frente a los sustitutivos", "ERRC, estrategias genéricas", "precio frente a sustitutivos; € ahorrados"),
              ("¿Funciona la economía unitaria?", "CAC, LTV, punto muerto, caja", "economía unitaria, punto muerto",
               "clientes de equilibrio; meses de caja"),
              ("¿Cómo captar primeros clientes?", "primer segmento, canal, socios", "canales del lienzo", "CAC por canal"),
              ("¿Cómo lo probamos barato?", "primero la hipótesis más arriesgada", "Lean Startup", "métrica del MVP frente a un umbral fijado")],
        rule="Lanza a escala solo cuando el SOM supere los clientes de equilibrio y el MVP supere un umbral fijado antes de la prueba: perseverar, "
             "iterar o pivotar.",
        desc="Descripción: la plantilla de lanzamiento: la pregunta a la izquierda, seis ramas (problema, tamaño de mercado, ventaja, economía "
             "unitaria, primeros clientes, prueba), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    launch_edge=dict(
        factors=["gratis para\nempezar", "nada que\nllevar", "sincroniza\nsolo", "compartir", "historial\nde archivos", "espacio"],
        lines=[("memoria USB", [2, 1, 1, 2, 1, 4], "grey"), ("correo a uno mismo", [5, 4, 1, 3, 2, 1], "orange"),
               ("Dropbox", [5, 5, 5, 4, 4, 2], "blue")],
        lo="bajo", hi="alto",
        errc=[("Eliminar", "un dispositivo que llevar y olvidar"), ("Incrementar", "compartir y el historial de archivos"),
              ("Reducir", "espacio gratis: 2 GB, más pagando"), ("Crear", "una carpeta que se sincroniza sola en cada ordenador")],
        note="Singularidad, no precio: la ventaja es el trabajo que el cliente deja de hacer, y el plan gratuito hace que probarlo no cueste "
             "nada (puntuaciones ilustrativas).",
        desc="Descripción: curva de valor de Dropbox frente a una memoria USB y el correo a uno mismo en seis factores, gratis para empezar, "
             "nada que llevar, sincronización sola, compartir, historial de archivos y espacio, con puntuaciones ilustrativas, y la matriz "
             "ERRC que se deduce."),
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
        rows=[("¿Dónde está la desviación?", "real frente a plan, unidad a unidad", "lectura de los anexos", "cumplimiento = real / plan; margen por unidad"),
              ("¿Estrategia o ejecución?", "encaje con el mercado; estructura, sistemas, personas", "matriz formulación × implantación, cinco fuerzas, 7S",
               "precio y cuota frente a rivales; plazo, rotación"),
              ("¿Qué corregimos?", "cambiar, reparar o salir", "Lewin, modos de entrada, salida", "coste de salir frente a coste de quedarse"),
              ("¿Cómo sabrá el consejo?", "KPI, metas, una regla de salida", "sistemas de control, CMI", "de 5 a 8 KPI con metas y fechas"),
              ("¿Qué propone el consejero delegado?", "diagnóstico y tres decisiones con fecha", "la pregunta integradora", "un objetivo revisado con su aritmética")],
        rule="Separa estrategia y ejecución antes de decidir: cambia lo que no encaja, arregla lo que se ejecuta mal, sal de lo que no se puede "
             "salvar y liga cada decisión a un KPI.",
        desc="Descripción: la plantilla de un plan que no da resultados: la pregunta a la izquierda, cinco ramas (la desviación, estrategia o ejecución, la "
             "corrección, el control, la propuesta del consejero delegado), cada una con su herramienta y su cifra, y la regla de decisión abajo."),
    turn_plan=dict(
        diag="Diagnóstico: buena estrategia, un plan que la desbordó, una experiencia diluida: el cuadrante problema.",
        cols=["ene–mar 2008", "abr–jun 2008", "jul–sep 2008", "oct–dic 2008"],
        lanes=[("Cambiar", "la estrategia", "grey"), ("Reparar", "la ejecución", "blue"), ("Salir", "de lo que no se salva", "red")],
        keep="Sin cambio: se mantienen la experiencia de café prémium y el tercer lugar",
        repair=[(0, "Feb: 7.100 tiendas cierran una tarde para formar a los baristas"), (1, "Abr: Pike Place Roast, molido en la tienda"),
                (3, "Oct: 10.000 encargados reunidos en Nueva Orleans")],
        repair_all="Durante 2008: máquinas de espresso más bajas, con el barista a la vista; una tarjeta de fidelización",
        exits=[(0, 1, "Ene: muchas menos aperturas en EE. UU."), (2, 2, "Jul: cerrar 600 tiendas de EE. UU. y 61 de las 84 de Australia")],
        res_t="Resultado", res="Beneficio neto: **316 M$** en 2008, récord de **946 M$** en 2010",
        desc="Descripción: las decisiones de Starbucks en 2008 como propuesta del consejero delegado, en una línea de tiempo: la estrategia se "
             "mantiene; la ejecución se repara con formación en febrero, Pike Place Roast en abril, máquinas nuevas y una tarjeta de "
             "fidelidad, y una convención de encargados en octubre; salidas con menos aperturas en enero y 600 cierres en EE. UU. y 61 en "
             "Australia en julio; el beneficio neto pasa de 316 millones de dólares en 2008 a un récord de 946 millones en 2010."),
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
        verdict="Una buena estrategia mal ejecutada, el cuadrante problema, con un plan que desbordó a la organización: arreglar la "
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
        s.line(316, cy, 326, cy, color="blue", sw=1.2)
        s.box(326, y, 140, rh, tool, tone="blue", size=9.5)
        s.line(466, cy, 476, cy, color="orange", sw=1.2)
        s.box(476, y, 160, rh, num_, tone="orange", size=9.5)
    s.box(4, yd, 86, 34, w["dec_rule"], tone="solid_green", size=10, bold=True)
    s.box(102, yd, 534, 34, d["rule"], tone="green", size=10)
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


def ex_entry_risk(L):
    """Case: a mature store's profit under three shocks of 10%, and the size of each shock that takes it to zero (illustrative)."""
    d = W[L]["entry_risk"]
    s = Svg(640, 300, d["desc"])
    s.text(320, 16, d["t"], size=11, bold=True)
    x0, k, base = 160, 250 / 87400.0, d["base"]
    rows = [(d["base_l"], d["base_s"], base)] + list(d["rows"])
    for i, (lab, sub, v) in enumerate(rows):
        y = 30 + i * 44
        s.text(x0 - 8, y + 12, lab, size=10.5, bold=True, anchor="end")
        s.text(x0 - 8, y + 25, sub, size=9.5, color="muted", anchor="end")
        c = C["blue"] if i == 0 else C["orange"]
        s.rect(x0, y, v * k, 28, fill=c, stroke=c, rx=2, opacity=0.88)
        s.text(x0 + base * k + 8, y + 18, usd(L, v), size=10.5, bold=True, anchor="start")
        if i:
            s.rect(x0 + v * k, y, (base - v) * k, 28, fill="red_s", stroke="red", rx=2, dash="3 2")
            s.text(x0 + base * k + 66, y + 18, usd(L, v - base), size=10.5, bold=True, color="red", anchor="start")
    s.line(x0 + base * k, 24, x0 + base * k, 194, color="muted", dash="3 2")
    s.text(8, 222, d["zero_t"], size=10.5, bold=True, anchor="start")
    x = 16 + text_width(d["zero_t"], 10.5, True)
    for z in d["zero"]:
        x += s.pill(x, 209, z, tone="red", size=10) + 8
    s.box(8, 238, 624, 56, d["note"], tone="orange", size=10)
    return s.render()


def ex_entry_cage(L):
    """Case: the four CAGE distances for Starbucks in China, how large, and what Starbucks did about each."""
    w, d = W[L], W[L]["cage"]
    s = Svg(640, 306, d["desc"])
    for i, (name, lvl, tone, far, did) in enumerate(d["cols"]):
        x = 8 + i * 158
        s.box(x, 6, 148, 42, lvl, title=name, tone="solid_" + tone if tone != "grey" else "grey", size=10.5, bold=True)
        s.box(x, 56, 148, 92, far, title=d["far"], tone="white", size=9.5, title_size=9.5)
        s.arrow(x + 74, 150, x + 74, 168, color="green", sw=1.4)
        s.box(x, 170, 148, 90, did, title=d["did"], tone="green", size=9.5, title_size=9.5)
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


def ex_ma_syn(L):
    """Case: Disney's announced cost synergies taken to present value, and the revenue synergies set apart by how certain they were."""
    d = W[L]["ma_syn"]
    s = Svg(640, 304, d["desc"])
    for i, (t, b) in enumerate(d["chain"]):
        x = 8 + i * 212
        s.box(x, 8, 196, 60, b, title=t, tone="green" if i == 2 else "blue", size=10.5, title_size=10)
        if i:
            s.arrow(x - 15, 38, x - 2, 38, color="fg", sw=1.4)
    s.text(8, 92, d["rev_h"], size=10.5, bold=True, color="orange", anchor="start")
    s.text(632, 92, d["cost_h"], size=10.5, bold=True, color="green", anchor="end")
    for i, (t, b) in enumerate(d["rev"]):
        s.box(8 + i * 140, 100, 132, 96, b, title=t, tone="orange", size=9.5, title_size=10, dash=True)
    t, b = d["cost"]
    s.box(452, 100, 180, 96, b, title=t, tone="green", size=9.5, title_size=10)
    s.arrow(16, 210, 624, 210, color="muted", sw=1.4)
    s.text(16, 226, d["axis_l"], size=9.5, color="muted", anchor="start")
    s.text(624, 226, d["axis_r"], size=9.5, color="muted", anchor="end")
    s.box(8, 238, 624, 58, d["note"], tone="grey", size=10)
    return s.render()


def ex_ma_modes(L):
    """Case: build, ally (license) or buy Fox, on the criteria of build, ally or buy."""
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
    s.line(366, Y(71.3), 384, Y(71.3), color="red", dash="2 2")
    s.arrow(380, Y(71.3) - 15, 380, Y(71.3) - 1, color="red", sw=1.3)
    s.arrow(380, Y(70.2) + 15, 380, Y(70.2) + 1, color="red", sw=1.3)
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


def ex_profit_peer(L):
    """Case: Ryanair's profit change against its closest rival's in the 2014 financial year (reported)."""
    d = W[L]["profit_peer"]
    s = Svg(640, 272, d["desc"])
    s.text(208, 16, d["t"], size=11, bold=True)
    zx, k = 210, 7.0
    for i, (name, v, sub) in enumerate(d["rows"]):
        y = 42 + i * 80
        s.line(zx, y - 5, zx, y + 35, color="muted")
        c = C["green"] if v > 0 else C["red"]
        s.text(8, y + 20, name, size=12, bold=True, anchor="start")
        s.rect(zx if v > 0 else zx + v * k, y, abs(v) * k, 30, fill=c, stroke=c, rx=2, opacity=0.88)
        lab = ("+%d%%" % v) if v > 0 else ("−%d%%" % -v)
        s.text(zx + v * k + (8 if v > 0 else -8), y + 21, lab, size=12.5, bold=True, color="green" if v > 0 else "red",
               anchor="start" if v > 0 else "end")
        s.text(8, y + 48, sub, size=9.5, color="muted", anchor="start")
    s.box(424, 26, 208, 172, d["box"], title=d["box_t"], tone="white", size=9.5, align="start", valign="top")
    s.box(8, 208, 624, 56, d["note"], tone="orange", size=10)
    return s.render()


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


def ex_growth_fund(L):
    """Case: Apple's sales and gross profit by segment in fiscal 2020, and the growth of the iPhone and of services (reported)."""
    d = W[L]["growth_fund"]
    s = Svg(640, 290, d["desc"])
    s.text(166, 16, d["l_t"], size=11, bold=True)
    X0, Wb = 8, 316
    for i, (lab, p, sv) in enumerate(d["bars"]):
        y = 48 + i * 70
        s.text(X0, y - 7, lab, size=10.5, bold=True, anchor="start")
        tot = p + sv
        wp = Wb * p / tot
        s.rect(X0, y, wp, 38, fill=TONE_C["grey"], stroke="white", rx=2)
        s.rect(X0 + wp, y, Wb - wp, 38, fill=C["green"], stroke="white", rx=2)
        s.text(X0 + wp / 2, y + 16, "%s %s" % (d["prod"], usd_bn(L, p)), size=10, color="white", bold=True)
        s.text(X0 + wp / 2, y + 31, "%d%%" % round(100 * p / tot), size=10, color="white")
        s.text(X0 + wp + (Wb - wp) / 2, y + 16, usd_bn(L, sv), size=10, color="white", bold=True)
        s.text(X0 + wp + (Wb - wp) / 2, y + 31, "%d%%" % round(100 * sv / tot), size=10, color="white")
    s.rect(X0, 186, 12, 12, fill=TONE_C["grey"], stroke=TONE_C["grey"], rx=3)
    s.text(X0 + 17, 196, d["prod"], size=10, color="muted", anchor="start")
    s.rect(X0 + 90, 186, 12, 12, fill=C["green"], stroke=C["green"], rx=3)
    s.text(X0 + 107, 196, d["serv"], size=10, color="muted", anchor="start")
    s.text(X0, 216, d["rate"], size=10, color="fg", anchor="start")
    s.text(490, 16, d["r_t"], size=11, bold=True)
    gx, gk = 436, 8.0
    for i, (name, g, sub) in enumerate(d["growth"]):
        y = 48 + i * 70
        c = C["green"] if g > 5 else TONE_C["grey"]
        s.text(gx - 8, y + 20, name, size=10.5, bold=True, anchor="end")
        s.rect(gx, y, max(g * gk, 2), 30, fill=c, stroke=c, rx=2)
        lab = "+%s%% %s" % (dec(L, g, 1 if g < 1 else 0), "a year" if L == "en" else "al año")
        if g * gk > 90:
            s.text(gx + g * gk - 8, y + 20, lab, size=10.5, bold=True, color="white", anchor="end")
        else:
            s.text(gx + max(g * gk, 2) + 8, y + 20, lab, size=10.5, bold=True, anchor="start")
        s.text(gx, y + 46, sub, size=9.5, color="muted", anchor="start")
        s.line(gx, y - 5, gx, y + 35, color="muted")
    s.box(8, 228, 624, 56, d["note"], tone="green", size=10)
    return s.render()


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


def ex_bm_fit(L):
    """Case: four conditions that favour a subscription, and where Adobe's design software stood on each (judged from the case)."""
    d = W[L]["bm_fit"]
    s = Svg(640, 310, d["desc"])
    sx0, sx1 = 196, 452
    s.text(sx0, 16, d["left"], size=10, bold=True, color="muted", anchor="start")
    s.text(sx1, 16, d["right"], size=10, bold=True, color="blue", anchor="end")
    s.text(548, 16, d["ev_h"], size=10, bold=True, color="muted")
    for i, (name, lo, hi, pos, ev) in enumerate(d["rows"]):
        y = 28 + i * 56
        cy = y + 18
        s.box(8, y, 176, 48, name, tone="grey", size=10.5, bold=True)
        s.line(sx0, cy, sx1, cy, color="line", sw=4)
        s.line(sx0, cy - 6, sx0, cy + 6, color="muted", sw=1.2)
        s.line(sx1, cy - 6, sx1, cy + 6, color="muted", sw=1.2)
        mx = sx0 + pos * (sx1 - sx0)
        s.line(sx0 + (sx1 - sx0) / 2, cy, mx, cy, color="blue", sw=4)
        s.circle(mx, cy, 8, tone="solid_blue")
        s.text(sx0, y + 42, lo, size=9, color="muted", anchor="start")
        s.text(sx1, y + 42, hi, size=9, color="muted", anchor="end")
        s.box(464, y, 168, 48, ev, tone="white", size=9.5, align="start")
    s.box(8, 254, 624, 50, d["note"], tone="blue", size=10)
    return s.render()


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


def ex_ops_demand(L):
    """Case: Model 3 reservations in the first week against cars built per quarter and per week (reported)."""
    d = W[L]["ops_demand"]
    s = Svg(640, 300, d["desc"])
    s.text(320, 16, d["t"], size=11, bold=True)
    x0, wt = 16, 608
    k = wt / 325000.0
    s.rect(x0, 28, wt, 44, fill="grey", stroke="line", rx=4)
    s.text(x0 + wt - 10, 55, d["res"], size=10.5, bold=True, anchor="end")
    x = x0
    shades = ["#c3ccd9", "#9fb2e6", "#7393e0", "#4f75d9", C["blue"]]
    for (q, v), c in zip(d["q"], shades):
        w = v * k
        s.rect(x, 28, w, 44, fill=c, stroke="white", sw=0.6, rx=0)
        if w > 46:
            s.text(x + w / 2, 54, q, size=9, color="white", bold=True)
        x += w
    s.line(x0, 80, x, 80, color="blue", sw=1.4)
    s.line(x0, 76, x0, 84, color="blue", sw=1.4)
    s.line(x, 76, x, 84, color="blue", sw=1.4)
    s.text(x0, 98, d["built"], size=10.5, bold=True, color="blue", anchor="start")
    s.text(x0, 126, d["w_t"], size=10.5, bold=True, anchor="start")
    bx, bk = 230, 340 / 5000.0
    for i, (lab, v, tone, vl) in enumerate(d["week"]):
        y = 136 + i * 30
        c = TONE_C[tone]
        s.text(bx - 8, y + 15, lab, size=10, anchor="end", color="fg")
        s.rect(bx, y, max(v * bk, 2), 22, fill=c, stroke=c, rx=2, opacity=0.9)
        s.text(bx + max(v * bk, 2) + 6, y + 15, vl, size=10, bold=True, anchor="start", color=tone if tone != "grey" else "fg")
    s.box(8, 236, 624, 58, d["note"], tone="orange", size=10)
    return s.render()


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


def ex_launch_edge(L):
    """Case: a value curve of Dropbox against the substitutes of 2008, and the ERRC grid it implies (scores illustrative)."""
    d = W[L]["launch_edge"]
    s = Svg(640, 300, d["desc"])
    xs = [70 + i * 64 for i in range(len(d["factors"]))]
    Y = lambda v: 196 - v * 30
    s.line(44, 196, xs[-1] + 26, 196, color="muted")
    s.line(44, 40, 44, 196, color="muted")
    s.text(38, Y(5) + 4, d["hi"], size=9, color="muted", anchor="end")
    s.text(38, Y(1) + 4, d["lo"], size=9, color="muted", anchor="end")
    for x, f in zip(xs, d["factors"]):
        s.text(x, 210, f, size=9, color="fg")
    lx = 50
    for name, vals, tone in d["lines"]:
        c = C["blue"] if tone == "blue" else (C["orange"] if tone == "orange" else TONE_C["grey"])
        sw, dash = (3, False) if tone == "blue" else (2, "5 3" if tone == "orange" else False)
        s.path("M" + " L".join("%s,%s" % (x, Y(v)) for x, v in zip(xs, vals)), color=c, sw=sw, dash=dash)
        for x, v in zip(xs, vals):
            s.circle(x, Y(v), 3.5, fill=c, stroke=c)
        s.line(lx, 14, lx + 18, 14, color=c, sw=sw, dash=dash)
        s.text(lx + 23, 18, name, size=10, color="fg", anchor="start", bold=tone == "blue")
        lx += 30 + text_width(name, 10, tone == "blue") + 14
    tones = {0: "red", 1: "green", 2: "orange", 3: "blue"}
    for i, (t, b) in enumerate(d["errc"]):
        x, y = 434 + (i % 2) * 101, 28 + (i // 2) * 100
        s.box(x, y, 96, 94, b, title=t, tone=tones[i], size=9.5, title_size=10.5)
    s.box(8, 236, 624, 58, d["note"], tone="blue", size=10)
    return s.render()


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


def ex_turn_plan(L):
    """Case: Starbucks' 2008 decisions laid out as the chief executive's proposal: change, repair, exit, dated, and the result."""
    d = W[L]["turn_plan"]
    s = Svg(640, 292, d["desc"])
    s.box(8, 6, 624, 30, d["diag"], tone="grey", size=10, bold=True)
    cx = [104 + i * 108 for i in range(4)]
    for x, t in zip(cx, d["cols"]):
        s.text(x + 51, 54, t, size=9.5, bold=True, color="muted")
    lanes = [(62, 44), (112, 106), (224, 62)]
    for (name, sub, tone), (y, h) in zip(d["lanes"], lanes):
        s.box(8, y, 88, h, sub, title=name, tone=tone, size=9, title_size=10.5)
    s.box(104, 62, 426, 44, d["keep"], tone="dashed", size=9.5)
    for col, t in d["repair"]:
        s.box(cx[col], 112, 102, 60, t, tone="blue", size=9)
    s.box(104, 178, 426, 40, d["repair_all"], tone="blue", size=9.5)
    for col, span, t in d["exits"]:
        s.box(cx[col], 224, 102 + (span - 1) * 108, 62, t, tone="red", size=9)
    s.box(538, 62, 94, 224, d["res"], title=d["res_t"], tone="solid_green", size=10.5, title_size=11)
    return s.render()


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


# ==================================================================== 12.9 the exhibits: framework and McDonald's
# Moved from unit 1 with its chapter. They draw on the plain svg.Svg (_Svg), with their own helpers and texts (WX), as they did there.
# McDonald's figures come from the course case and its exhibits ($ millions, 2010 to 2014): sales 24,075 / 27,006 / 27,567 / 28,106 /
# 27,441; net income 4,946 / 5,503 / 5,465 / 5,586 / 4,758; cost of goods sold 15,704 (2013) and 15,446 (2014); SG&A 2,386 and 2,488.
MCD_SALES = [24075, 27006, 27567, 28106, 27441]
MCD_NETI = [4946, 5503, 5465, 5586, 4758]
MCD_YEARS = [2010, 2011, 2012, 2013, 2014]


def _xpc(L, v, dec=1, sign=False):
    """Percentage with one decimal: 12.4% / 12,4%; a typographic minus."""
    t = "%.*f" % (dec, abs(v))
    if L == "es":
        t = t.replace(".", ",")
    return ("−" if v < 0 else ("+" if sign and v > 0 else "")) + t + "%"


def _xdec(L, v, d=1):
    t = "%.*f" % (d, v)
    return t.replace(".", ",") if L == "es" else t


def _xbox(s, x, y, w, h, text="", size=10.5, title=None, title_size=None, pad=8, **kw):
    """box() with a safety margin (text_width runs short on digits and accents) that refuses text taller than the box."""
    pad = pad + 2 + 0.035 * w if kw.get("tone") != "none" else pad + 2
    ts = title_size or size
    tl = wrap(title, w - 2 * pad, ts, True) if title else []
    body = wrap(text, w - 2 * pad, size, kw.get("bold", False)) if text else []
    need = len(tl) * ts * 1.25 + len(body) * size * 1.25 + (3 if tl and body else 0)
    if need > h - 2:
        raise ValueError("box too small (%d > %d): %s" % (need, h, (title or "") + " " + text))
    return s.box(x, y, w, h, text, size=size, title=title, title_size=title_size, pad=pad, **kw)


WX = {
    "en": dict(
        # ---------------------------------------------------------------- 12.9 exhibits: framework
        xf_desc="Description: the three calculations that turn an exhibit into a diagnosis: change against a reference, proportion (shares and "
                "margins) and non-financial signals, which together give one diagnosis sentence whose numbers become evidence in the arguments.",
        xf_tab="Exhibit: raw figures", xf_cols=("year 1", "year 2", "plan"), xf_rows=["Sales", "Costs", "Profit", "Customers", "Staff"],
        xf_check="units? years? source?",
        xf_calcs=[("1. Change against a reference", "(new − reference) / reference; the reference is last year, the plan, a rival or the market"),
                  ("2. Proportion", "part / total, profit / sales, per store or per customer: what the totals hide"),
                  ("3. Signals", "satisfaction, service time, complaints, staff turnover: why the money moved")],
        xf_diag_t="Diagnosis", xf_diag="where the problem is, how big it is and why, in one sentence",
        xf_ev="each calculated number becomes evidence in an argument",
        xf_note="Transform, never copy: a calculated number is evidence; a copied one is decoration.",
        # case: diagnosis
        dg_desc="Description: McDonald's diagnosis built from its exhibits as one big number and its drivers. How big: net income down 14.8 "
                "percent in 2014 on sales down 2.4 percent. Where: in McDonald's, not the market, since its shares rose 5 percent against 36 for "
                "the S&P 500. Why: it lost customers (satisfaction 67, last of 17 chains; a 189-second drive-through; 121 menu items) and its "
                "costs did not fall with its sales (net margin from 19.9 to 17.3 percent). Below, the diagnosis in one sentence.",
        dg_big=("How big?", "−14.8%", "net income in 2014", "on sales −2.4%", "change", "blue"),
        dg_where=("Where? In McDonald's, not the market", "change", "blue", [("McDonald's shares", 5), ("S&P 500", 36)], "Jan 2013 to Sep 2015"),
        dg_why=[("Why? It lost customers", "signals", "green", "satisfaction 67, last of 17 chains; a 189-second drive-through; 121 menu items"),
                ("Why? Costs did not fall with sales", "proportion", "orange", "net margin 19.9% → 17.3%: losing $665m of sales cost $828m of net income")],
        dg_diag="**Diagnosis:** the slump is McDonald's own: it lost customers by losing speed and trust, and its costs did not fall with its sales.",
        # case: change
        mc_desc="Description: McDonald's sales and net income from 2010 to 2014 with their yearly change: sales 24.1, 27.0, 27.6, 28.1 and 27.4 "
                "billion dollars; net income 4.9, 5.5, 5.5, 5.6 and 4.8. Right: 2014 against 2013, the 2012 result against its own goal, and the "
                "shares against the market.",
        mc_t1="Sales, $bn (Exhibit 2)", mc_t2="Net income, $bn",
        mc_r=[("Against last year", "2014: sales **−2.4%**, net income **−14.8%**"),
              ("Against its own goal", "2012: operating income **+1%**, goal 6–7%"),
              ("Against the market", "shares **+5%**, S&P 500 **+36%** (2013–15)"),
              ("So", "the slump is **McDonald's own**")],
        # case: ratio
        mm_desc="Description: McDonald's net margin from 2010 to 2014: 20.5, 20.4, 19.8, 19.9 and 17.3 percent. Right: the two margins computed, "
                "the dollars lost in 2014 (665 million of sales, 828 million of net income) and why: costs did not fall with sales.",
        mm_t="Net margin = net income / sales",
        mm_r=[("Net margin 2013", "5,586 / 28,106 = **19.9%**"), ("Net margin 2014", "4,758 / 27,441 = **17.3%**"),
              ("Lost in 2014", "sales **−$665m**; net income **−$828m**"),
              ("Why", "cost of goods −1.6%, SG&A **+4.3%**"),
              ("So", "costs do not fall with sales")],
        # case: signals
        ms_desc="Description: customer satisfaction scores for 2015: Chick-fil-A 86, Chipotle 83, Panera 80, all limited-service restaurants 77, "
                "Wendy's 73, Burger King 72, McDonald's 67. Right: the chain of signals from a 121-item menu to slower service, lower "
                "satisfaction, fewer young visitors and falling sales.",
        ms_t="Customer satisfaction 2015 (Exhibit 11, 0–100)",
        ms_bars=[("Chick-fil-A", 86), ("Chipotle", 83), ("Panera", 80), ("All chains", 77), ("Wendy's", 73), ("Burger King", 72), ("McDonald's", 67)],
        ms_mcd="McDonald's", ms_avg="All chains", ms_drop="−6% in a year",
        ms_chain=[("Menu", "33 items in 1990, 121 in 2014"), ("Service", "189-second drive-through, about a minute slower than Wendy's"),
                  ("Satisfaction", "67, last of 17 chains"), ("Visits", "19–21-year-olds −12.9% (2011–14)"), ("Sales", "−2.4% in 2014")],
    ),
    "es": dict(
        xf_desc="Descripción: los tres cálculos que convierten un anexo en un diagnóstico: variación frente a una referencia, proporción (pesos y "
                "márgenes) y señales no financieras, que juntos dan una frase de diagnóstico cuyas cifras pasan a ser la evidencia de los argumentos.",
        xf_tab="Anexo: cifras en bruto", xf_cols=("año 1", "año 2", "plan"), xf_rows=["Ventas", "Costes", "Beneficio", "Clientes", "Plantilla"],
        xf_check="¿unidades? ¿años? ¿fuente?",
        xf_calcs=[("1. Variación frente a una referencia", "(nuevo − referencia) / referencia; la referencia es el año anterior, el plan, un rival o el mercado"),
                  ("2. Proporción", "parte / total, beneficio / ventas, por tienda o por cliente: lo que los totales esconden"),
                  ("3. Señales", "satisfacción, tiempo de servicio, quejas, rotación de personal: por qué se movió el dinero")],
        xf_diag_t="Diagnóstico", xf_diag="dónde está el problema, de qué tamaño es y por qué, en una frase",
        xf_ev="cada cifra calculada pasa a ser evidencia en un argumento",
        xf_note="Transforma, nunca copies: una cifra calculada es evidencia; una copiada es decoración.",
        dg_desc="Descripción: el diagnóstico de McDonald's construido con sus anexos como una gran cifra y sus causas. De qué tamaño: el "
                "beneficio neto baja un 14,8 por ciento en 2014 con ventas un 2,4 por ciento más bajas. Dónde: en McDonald's, no en el mercado, "
                "porque su acción sube un 5 por ciento frente al 36 del S&P 500. Por qué: perdió clientes (satisfacción 67, la última de 17 cadenas; "
                "autoservicio de 189 segundos; 121 productos) y sus costes no bajaron con sus ventas (margen neto del 19,9 al 17,3 por ciento). "
                "Abajo, el diagnóstico en una frase.",
        dg_big=("¿De qué tamaño?", "−14,8%", "beneficio neto en 2014", "con ventas −2,4%", "variación", "blue"),
        dg_where=("¿Dónde? En McDonald's, no en el mercado", "variación", "blue", [("Acción de McDonald's", 5), ("S&P 500", 36)], "ene. 2013 a sep. 2015"),
        dg_why=[("¿Por qué? Perdió clientes", "señales", "green", "satisfacción 67, la última de 17 cadenas; autoservicio de 189 segundos; 121 productos en la carta"),
                ("¿Por qué? Los costes no bajaron con las ventas", "proporción", "orange", "margen neto del 19,9% al 17,3%: perder 665 M$ de ventas costó 828 M$ de beneficio")],
        dg_diag="**Diagnóstico:** la caída es de McDonald's: perdió clientes al perder rapidez y confianza, y sus costes no bajaron con sus ventas.",
        mc_desc="Descripción: ventas y beneficio neto de McDonald's de 2010 a 2014 con su variación anual: ventas de 24,1; 27,0; 27,6; 28,1 y 27,4 "
                "miles de millones de dólares; beneficio neto de 4,9; 5,5; 5,5; 5,6 y 4,8. A la derecha: 2014 frente a 2013, el resultado de 2012 "
                "frente a su propio objetivo y la acción frente al mercado.",
        mc_t1="Ventas, mil M$ (anexo 2)", mc_t2="Beneficio neto, mil M$",
        mc_r=[("Frente al año anterior", "2014: ventas **−2,4%**, beneficio **−14,8%**"),
              ("Frente a su objetivo", "2012: beneficio operativo **+1%**; meta 6–7%"),
              ("Frente al mercado", "acción **+5%**, S&P 500 **+36%** (2013–15)"),
              ("Por tanto", "la caída es **de McDonald's**")],
        mm_desc="Descripción: margen neto de McDonald's de 2010 a 2014: 20,5; 20,4; 19,8; 19,9 y 17,3 por ciento. A la derecha: los dos márgenes "
                "calculados, los dólares perdidos en 2014 (665 millones de ventas, 828 millones de beneficio neto) y el porqué: los costes no "
                "bajaron con las ventas.",
        mm_t="Margen neto = beneficio neto / ventas",
        mm_r=[("Margen neto 2013", "5.586 / 28.106 = **19,9%**"), ("Margen neto 2014", "4.758 / 27.441 = **17,3%**"),
              ("Perdido en 2014", "ventas **−665 M$**; beneficio **−828 M$**"),
              ("Por qué", "coste de ventas −1,6%, gastos generales **+4,3%**"),
              ("Por tanto", "los costes no bajan con las ventas")],
        ms_desc="Descripción: índice de satisfacción del cliente de 2015: Chick-fil-A 86, Chipotle 83, Panera 80, todas las cadenas 77, Wendy's 73, "
                "Burger King 72, McDonald's 67. A la derecha: la cadena de señales desde una carta de 121 productos hasta un servicio más lento, "
                "menos satisfacción, menos visitas de jóvenes y ventas a la baja.",
        ms_t="Satisfacción del cliente 2015 (anexo 11, 0–100)",
        ms_bars=[("Chick-fil-A", 86), ("Chipotle", 83), ("Panera", 80), ("Todas", 77), ("Wendy's", 73), ("Burger King", 72), ("McDonald's", 67)],
        ms_mcd="McDonald's", ms_avg="Todas", ms_drop="−6% en un año",
        ms_chain=[("Carta", "33 productos en 1990, 121 en 2014"), ("Servicio", "189 segundos en el autoservicio, casi un minuto más que Wendy's"),
                  ("Satisfacción", "67, la última de 17 cadenas"), ("Visitas", "jóvenes de 19 a 21 años −12,9% (2011–14)"), ("Ventas", "−2,4% en 2014")],
    ),
}


def fig_exhibits(L):
    """The framework alone: a raw exhibit, the three calculations and the diagnosis they give."""
    w = WX[L]
    s = _Svg(640, 300, w["xf_desc"])
    # the raw table
    s.rect(20, 30, 180, 200, fill="white", stroke="line", rx=6)
    s.text(110, 20, w["xf_tab"], size=11, bold=True)
    for j, c in enumerate(w["xf_cols"]):
        s.text(108 + j * 34, 50, c, size=8.5, color="muted", bold=True)
    for i, r in enumerate(w["xf_rows"]):
        y = 62 + i * 32
        s.rect(26, y, 168, 26, fill="grey" if i % 2 == 0 else "white", stroke="light", rx=3)
        s.text(32, y + 17, r, size=9.5, anchor="start")
        for j in range(3):
            s.rect(96 + j * 34, y + 9, 24 - (i + j) % 3 * 4, 8, fill="light", stroke="light", rx=2)
    s.text(110, 250, w["xf_check"], size=10, color="muted", italic=True)
    # the three calculations
    tones = ["blue", "orange", "green"]
    ys = [30, 110, 190]
    for (t, b), y, tone in zip(w["xf_calcs"], ys, tones):
        _xbox(s, 232, y, 226, 72, b, title=t, tone=tone, size=10, title_size=10.5)
        s.arrow(202, 130, 230, y + 36, color="muted", sw=1.2)
        s.arrow(459, y + 36, 486, 118, color="muted", sw=1.2)
    _xbox(s, 488, 70, 132, 96, w["xf_diag"], title=w["xf_diag_t"], tone="solid_blue", size=10.5, title_size=12)
    _xbox(s, 488, 186, 132, 76, w["xf_ev"], tone="grey", size=10)
    s.arrow(554, 168, 554, 184, color="muted", sw=1.2)
    s.text(320, 290, w["xf_note"], size=10.5, color="muted", italic=True)
    return s.render()


def ex_mcd_diagnosis(L):
    """Case: McDonald's diagnosis as one big number and its drivers (how big, where, why), each tagged with the calculation behind it."""
    w = WX[L]
    s = _Svg(640, 304, w["dg_desc"])
    # how big: the number
    q, big, l1, l2, tag, tone = w["dg_big"]
    s.rect(20, 10, 196, 208, fill="white", stroke="line", rx=8)
    s.text(118, 34, q, size=12, bold=True)
    s.pill(118, 44, tag, tone=tone, size=9, h=15, pad=6, anchor="middle")
    s.text(118, 138, big, size=44, bold=True, color="red")
    s.text(118, 166, l1, size=11)
    s.text(118, 186, l2, size=11, color="muted")
    # where: against the market
    q, tag, tone, bars, period = w["dg_where"]
    x0, x1 = 228, 620
    s.rect(x0, 10, x1 - x0, 88, fill="white", stroke="line", rx=8)
    s.text(x0 + 14, 30, q, size=12, bold=True, anchor="start")
    s.pill(x1 - 12, 19, tag, tone=tone, size=9, h=15, pad=6, anchor="end")
    bx, scale = x0 + 150, 170 / 36
    for i, (lab, v) in enumerate(bars):
        y = 42 + i * 21
        s.text(bx - 8, y + 11, lab, size=10.5, anchor="end")
        s.rect(bx, y, v * scale, 15, fill="red" if i == 0 else "muted", stroke="none", rx=2)
        s.text(bx + v * scale + 6, y + 11.5, "+%d%%" % v, size=10.5, bold=True, anchor="start", color="red" if i == 0 else "fg")
    s.text(x1 - 12, 90, period, size=9, color="muted", anchor="end", italic=True)
    # why: two drivers
    for i, (q, tag, tone, body) in enumerate(w["dg_why"]):
        y = 106 + i * 58
        s.rect(x0, y, x1 - x0, 54, fill=tone + "_s", stroke=tone, rx=8)
        pw = s.pill(x1 - 12, y + 7, tag, tone=tone, size=9, h=15, pad=6, anchor="end")
        if 14 + text_width(q, 11.5, True) + pw + 20 > x1 - x0:
            raise ValueError("why header collides with its tag: " + q)
        s.text(x0 + 14, y + 19, q, size=11.5, bold=True, anchor="start", color=tone)
        lines = wrap(body, x1 - x0 - 28, 9.5)
        if len(lines) > 2:
            raise ValueError("why text too long: " + body)
        s.text(x0 + 14, y + 35, lines, size=9.5, anchor="start")
    # the sentence
    for x in (118, 424):
        s.arrow(x, 219, x, 236, color="muted", sw=1.3)
    _xbox(s, 20, 238, 600, 58, w["dg_diag"], tone="solid_blue", size=11, pad=14)
    return s.render()


def _xbars(s, L, x0, base, vals, k, step, bw, color, title, ty, prev=None, gsize=9.5):
    s.text(x0 - 6, ty, title, size=10.5, bold=True, anchor="start")
    for i, (yr, v) in enumerate(zip(MCD_YEARS, vals)):
        bx = x0 + i * step
        h = v / 1000 * k
        red = i == len(vals) - 1
        c = C["red"] if red else color
        s.rect(bx, base - h, bw, h, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + bw / 2, base - h - 4, _xdec(L, v / 1000), size=10, bold=True, color="red" if red else "fg")
        s.text(bx + bw / 2, base + 12, str(yr), size=9.5, color="muted")
        if i:
            g = 100 * (v / vals[i - 1] - 1)
            s.text(bx + bw / 2, base + 24, _xpc(L, g, sign=True), size=gsize, bold=True, color="red" if g < 0 else "green")
    s.line(x0 - 6, base, x0 + 4 * step + bw + 6, base, color="muted")


def ex_mcd_change(L):
    """Case: change against three references: last year, the firm's own goal, the market."""
    w = WX[L]
    s = _Svg(640, 300, w["mc_desc"])
    _xbars(s, L, 36, 128, MCD_SALES, 3.3, 58, 38, C["blue"], w["mc_t1"], 18)
    _xbars(s, L, 36, 268, MCD_NETI, 13, 58, 38, C["blue"], w["mc_t2"], 168)
    _rows(s, 352, 26, 270, w["mc_r"], rh=46)
    return s.render()


def ex_mcd_ratio(L):
    """Case: proportion; the net margin by year and why it fell in 2014."""
    w = WX[L]
    s = _Svg(640, 290, w["mm_desc"])
    s.text(170, 18, w["mm_t"], size=11, bold=True)
    base, k = 246, 9.5
    for i, (yr, sv, nv) in enumerate(zip(MCD_YEARS, MCD_SALES, MCD_NETI)):
        m = 100 * nv / sv
        bx = 40 + i * 58
        red = i == 4
        c = C["red"] if red else C["blue"]
        s.rect(bx, base - m * k, 40, m * k, fill=c, stroke=c, rx=2, opacity=0.85)
        s.text(bx + 20, base - m * k - 5, _xpc(L, m), size=10.5, bold=True, color="red" if red else "fg")
        s.text(bx + 20, base + 14, str(yr), size=10, color="muted")
    s.line(30, base, 320, base, color="muted")
    _rows(s, 350, 26, 274, w["mm_r"], rh=46)
    return s.render()


def ex_mcd_signals(L):
    """Case: non-financial signals; customer satisfaction against rivals and the chain from menu to sales."""
    w = WX[L]
    s = _Svg(640, 320, w["ms_desc"])
    s.text(170, 18, w["ms_t"], size=11, bold=True)
    x0, k = 118, 2.1
    for i, (n, v) in enumerate(w["ms_bars"]):
        y = 34 + i * 36
        mcd, avg = n == w["ms_mcd"], n == w["ms_avg"]
        c = C["red"] if mcd else (C["muted"] if avg else C["blue"])
        s.text(x0 - 6, y + 15, n, size=10, bold=mcd, anchor="end", color="red" if mcd else "fg")
        s.rect(x0, y + 3, v * k, 18, fill=c, stroke=c, rx=2, opacity=0.85 if not avg else 0.5)
        s.text(x0 + v * k + 5, y + 16, str(v), size=10.5, bold=True, anchor="start", color="red" if mcd else "fg")
        if mcd:
            s.text(x0 + v * k + 26, y + 16, w["ms_drop"], size=10, anchor="start", color="red")
    s.line(x0, 30, x0, 290, color="muted")
    for i, (t, b) in enumerate(w["ms_chain"]):
        y = 14 + i * 64
        _xbox(s, 400, y, 220, 44, b, title=t, tone="red" if i == 4 else "orange", size=10, title_size=10.5)
        if i:
            s.arrow(510, y - 18, 510, y - 2, color="fg", sw=1.3)
    return s.render()
