"""Unit 9: going abroad, international strategy (module 9: Amazon in emerging markets, the running case of the unit)."""
from svg import Svg, TONES, text_width
import bilingual.u09 as B

N = 9
TITLE = "Going abroad: international strategy"
SHORT = "International strategy"

INTRO = [
    'Unit 9 covers going abroad: why (motives and risks), which international strategy (cost pressure against local adaptation), how to enter (export to subsidiary), how far each country is (CAGE) and whether it creates value (ADDING, RATs and CATs).',
    'It carries the heaviest exam questions: place the company in the matrix, compare entry modes, judge whether a country is worth it.',
    'Cases: Amazon in emerging markets and Termoibérica.',
]

KEYWORDS = [
    ("Multinational", "a company that operates in two or more countries and manages them to maximise the profit of the group as a whole."),
    ("Pressure for cost reduction", "how hard price competition pushes for standard products, scale and cheap locations; the vertical axis of the matrix."),
    ("Pressure for local adaptation", "how much customers, standards, channels and governments require a different offer in each country; the horizontal axis."),
    ("Global vs multidomestic industry", "global when a firm's position in one country depends on its position in others; multidomestic when each country competes on its own."),
    ("Entry mode", "how the firm enters a country: export, licence or franchise, alliance or joint venture, wholly owned subsidiary."),
    ("Offshoring and outsourcing", "moving an activity to another country, and contracting it out to another firm; the two can be combined."),
    ("CAGE", "cultural, administrative, geographic and economic distance between two countries."),
    ("ADDING", "six ways going abroad can create value: adding volume, decreasing costs, differentiating, improving industry attractiveness, normalising risk, generating knowledge."),
]

SM_BIG = dict(
    title="The international question in five moves",
    sm=[
        "<b>Why</b>: motives with a number (home share, price gap, concentration) and the risks of each country with their fix; ADDING tests the value.",
        "<b>Where</b>: market size and growth, discounted by CAGE distance; region by region before going global.",
        "<b>Which strategy</b>: place the industry and each country on cost pressure × local adaptation; name the strategy, what to standardise and what to adapt.",
        "<b>How to enter</b>: export, licence or franchise, joint venture or own subsidiary, compared on control, commitment, speed and risk, plus payback.",
        "<b>With what</b>: are your capabilities relevant, appropriable and transferable (RATs)? What do partners and acquisitions bring (CATs)?",
    ],
    rule="Why → where → which strategy → how to enter → with what capabilities.",
)


# ------------------------------------------------------------------ 9.1 motives and risks
def mini_motives():
    s = Svg(200, 110, "A balance with motives on the heavier left pan and risks on the right pan.")
    s.polygon([(100, 50), (88, 96), (112, 96)], fill="light", stroke="muted")
    s.line(30, 58, 170, 42, color="fg", sw=2.2)
    s.line(30, 58, 30, 70, color="muted")
    s.line(170, 42, 170, 54, color="muted")
    s.path("M8,70 Q30,86 52,70 Z", color="green", fill="green_s", sw=1.4)
    s.path("M148,54 Q170,70 192,54 Z", color="red", fill="red_s", sw=1.4)
    s.text(30, 100, "motives", size=10, color="green", bold=True)
    s.text(170, 84, "risks", size=10, color="red", bold=True)
    s.text(6, 22, "scale, cost,", size=9, color="green", anchor="start")
    s.text(6, 33, "risk spreading", size=9, color="green", anchor="start")
    s.text(196, 12, "political,", size=9, color="red", anchor="end")
    s.text(196, 23, "currency, culture", size=9, color="red", anchor="end")
    return s.render()


# ------------------------------------------------------------------ 9.2 matrix
def mini_matrix():
    s = Svg(200, 110, "Two crossing arrows for cost pressure and local adaptation with the letters G, T, I and M in the quadrants and a curved arrow from I to T.")
    s.arrow(100, 104, 100, 6, color="muted", sw=1.3)
    s.arrow(24, 56, 192, 56, color="muted", sw=1.3)
    s.text(106, 14, "cost", size=9, color="muted", anchor="start")
    s.text(190, 68, "adaptation", size=9, color="muted", anchor="end")
    for x, y, t, c in [(58, 34, "Global", "fg"), (146, 34, "Transnat.", "green"), (58, 86, "International", "orange"), (146, 92, "Multidom.", "fg")]:
        s.text(x, y, t, size=9.5, color=c, bold=True)
    s.path("M62,76 Q66,44 118,30", color="green", sw=1.6, head="end", dash="4 2")
    return s.render()


# ------------------------------------------------------------------ 9.3 entry modes
def mini_entry():
    s = Svg(200, 110, "Four rising bars: export, licence, joint venture, own subsidiary; more control means more risk.")
    for i, (t, h) in enumerate([("export", 16), ("licence", 32), ("JV", 50), ("own", 70)]):
        x = 18 + i * 44
        s.rect(x, 88 - h, 34, h, fill="#2f5bd3", stroke="#2f5bd3", rx=3, opacity=0.35 + 0.18 * i)
        s.text(x + 17, 101, t, size=9, color="fg")
    s.text(10, 14, "more control = more", size=9.5, color="muted", anchor="start")
    s.text(10, 26, "money and risk", size=9.5, color="muted", anchor="start")
    s.line(8, 88, 192, 88, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.4 CAGE
def mini_cage():
    s = Svg(200, 110, "Four bars for Spain to Morocco: cultural high, administrative medium, geographic low, economic high.")
    s.text(100, 14, "Spain → Morocco", size=9.5, bold=True)
    for i, (l, h, c) in enumerate([("C", 60, "#b03a3a"), ("A", 36, "#b8460f"), ("G", 14, "#1f7a4d"), ("E", 54, "#b03a3a")]):
        x = 30 + i * 38
        s.rect(x, 88 - h, 28, h, fill=c, stroke=c, rx=3, opacity=0.85)
        s.text(x + 14, 102, l, size=10.5, bold=True)
    s.line(22, 88, 178, 88, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.5 ADDING
def mini_adding():
    s = Svg(200, 110, "Six letter tiles A D D I N G; under A a warning that volume is not value.")
    for k, l in enumerate("ADDING"):
        x = 10 + k * 31
        s.rect(x, 22, 27, 34, fill="#2f5bd3" if k else "#b8460f", stroke="#2f5bd3" if k else "#b8460f", rx=4, opacity=0.9)
        s.text(x + 13.5, 45, l, size=14, color="#ffffff", bold=True)
    s.text(23, 74, "volume ≠ value", size=9.5, color="orange", bold=True, anchor="start")
    s.text(100, 96, "six ways abroad can pay", size=9.5, color="muted")
    return s.render()


# ------------------------------------------------------------------ 9.6 regional, RATs and CATs
def mini_regional():
    s = Svg(200, 110, "Three regions as circles; most dots, the firm's sales, sit in the home region.")
    s.circle(60, 48, 34, fill="blue_s", stroke="blue")
    s.circle(150, 32, 23, fill="white", stroke="line")
    s.circle(152, 84, 18, fill="white", stroke="line")
    for x, y in [(46, 36), (62, 28), (74, 44), (52, 56), (66, 64), (40, 50), (78, 30)]:
        s.circle(x, y, 3, tone="solid_blue")
    s.circle(150, 44, 3, tone="solid_blue")
    s.text(60, 100, "home region", size=9.5, color="blue", bold=True)
    s.text(150, 32, "Americas", size=8.5, color="muted")
    s.text(152, 87, "Asia", size=8.5, color="muted")
    return s.render()


CHAPTERS = [
    dict(
        title="Why go abroad, and what can go wrong",
        lead="A good answer gives the motive with a number and the risks country by country, each with the way it is managed.",
        mini=mini_motives(),
        gl="Motives: location, scale, risk spreading, reverse innovation. Risks: political, economic, currency, management.",
        steps=[dict(
            id="u9-motives",
            title="Motives, risks and the hidden costs of offshoring",
            kp="A firm goes abroad for four kinds of <b>motive</b>: to grow beyond a saturated home market and spread its fixed costs over more "
               "units, to <b>optimise the location</b> of each value-chain activity (for performance, cost or risk), to spread its risk across "
               "economies, and to learn, as when <b>reverse innovation</b> brings home products designed abroad. Against them stand four families "
               "of <b>risk</b>: political, economic, currency and management. Offshoring, moving an activity to a cheaper country, saves on wages "
               "but carries hidden costs that must be netted before the saving is claimed.",
            fig=B.fig_motives_frame("en"),
            ft="The framework: motives push, risks hold back, each risk with its fix",
            side=["Read left to right: each motive needs a number and each risk a fix; the two calculations at the bottom are the ones exam "
                  "questions ask for."],
            cap="Motives and risks of going abroad, the remedy for each risk and the two calculations that put numbers on them, drawn without a company.",
            pts=[
                ("Motives: why go abroad", "Growth comes first when the home market is saturated: a firm with a high share at home can only grow "
                 "by taking customers from rivals, while a new country adds customers. Going abroad also spreads fixed costs (research, a platform, "
                 "a brand) over more units, which lowers the average cost; this is the volume and cost logic that ADDING tests later. "
                 "Spreading risk means depending less on one economy, one currency and one regulator. Learning is the subtlest motive: reverse "
                 "innovation designs simpler, cheaper products for emerging markets and then sells them at home. A motive only convinces with a "
                 "number attached: the size of the market, the share at home, the cost gap."),
                ("Where and when", "Location economies come from placing each activity where it performs best: research where the talent is, "
                 "production where it is cheap or close to the customer, service next to the buyer. The answer can differ activity by activity, "
                 "which is the root of the transnational strategy. Timing matters too: entering before a rival can lock in customers, "
                 "suppliers and the best partners, and firms often follow their home customers abroad. Entering early has a price, since the first "
                 "entrant pays to build the market and to learn rules that later entrants find already written."),
                ("Political and economic risk", "Political risk runs from unrest and arbitrary rule changes to the expropriation of assets; it is "
                 "highest where institutions are weak and governments can rewrite the rules for foreign firms after they have invested. It is "
                 "managed by diversifying across countries, building coalitions with local stakeholders and taking local partners, and it is "
                 "measured with country-risk ratings and corruption indices. Economic risk threatens the firm's assets inside the market, above all "
                 "through piracy and counterfeits where intellectual property is weakly enforced; it is reduced by protecting that property and "
                 "controlling the channel. Both risks grow with the capital committed in the country, which is why they weigh on the entry mode."),
                ("Currency risk", "Sales earned in the local currency are worth less at home when that currency falls: value at home = local "
                 "sales ÷ exchange rate, so if the rate rises by 20% (more local units per dollar or euro), the same sales are worth a sixth less "
                 "at home without a single lost customer. The damage depends on where the costs are. If they are in the same currency as the "
                 "sales, the local margin is untouched and only its translated size shrinks, a natural hedge; if they are fixed in the home "
                 "currency, a fall can turn a profit into a loss. Forward contracts and options cover the next months, but only matching costs to "
                 "revenues protects a long-term position."),
                ("Management risk", "Management risk comes from the distance between headquarters and the country: language, culture, incomes, "
                 "distribution channels and ways of doing business that home managers do not know. It shows when decisions taken at headquarters "
                 "do not fit the market, such as a store, a price or a way of paying copied from home. It is managed by giving local managers real "
                 "decision rights, hiring people who know the market and learning before committing; CAGE is the tool that measures how "
                 "large this distance is for each pair of countries."),
                ("Offshoring and its hidden costs", "Offshoring moves an activity to another country; outsourcing hands it to another firm, and "
                 "the two can be combined. The visible saving is the gap between the quote abroad and the cost at home, but the true cost adds "
                 "transport and tariffs, coordination and travel, slower answers across time zones, staff turnover and training, the protection of "
                 "intellectual property and wage inflation in the low-cost country. Those hidden costs can halve the saving and grow with the "
                 "complexity of the activity, so the decision compares true costs over several years, not quotes."),
            ],
            how=["In a case, give each motive its number and each risk its fix, country by country; then turn the currency exposure and any "
                 "offshoring into the two calculations of the framework. If spreading risk is claimed as a motive, check that the new country does "
                 "not add more risk than it spreads."],
            case=dict(name="Amazon in India", ctx=[
                "Amazon launched Amazon.in in 2013, fifteen years after its first stores abroad, as a marketplace for Indian sellers, and Jeff "
                "Bezos pledged $2bn in 2014 and $3bn more in 2016 to build it. India offered about 1.4 billion people, hundreds of millions of new "
                "internet users and a retail trade still almost entirely offline, while Walmart's purchase of 77% of Flipkart, the local leader, for "
                "$16bn in 2018 showed that a rival with deep pockets was racing for the same market. The risks arrived quickly: in February 2019 "
                "new foreign-investment rules barred marketplaces from selling the goods of sellers in which they held stakes, and the rupee fell "
                "from about 61 to about 84 per dollar between 2014 and 2024. Amazon also runs some of its largest engineering centres in India. "
                "The sales on the currency slide and the index on the offshoring slide are illustrative, chosen to make each point of the theory "
                "visible."]),
            figs=[
                dict(case=True, t="Motives: growth and a rival's clock made India a $5bn bet", fig=B.ex_motives("en"),
                     cap="Each motive for Amazon's entry into India, with the evidence and the number behind it.",
                     side=["Growth, shared fixed costs and Walmart's move on Flipkart carry the case; spreading risk is missing, since India adds "
                           "risk to Amazon rather than spreading it."]),
                dict(case=True, t="Risks with their fix: India's 2019 rules, fakes, a falling rupee, Seattle",
                     fig=B.ex_risks("en"),
                     cap="The four families of risk as they appeared in Amazon's Indian and Chinese ventures, each with the response.",
                     side=["The 2019 rules are political risk in its typical form: the market stays open, but the rules for foreign firms change "
                           "after the investment is made."]),
                dict(case=True, t="Currency risk: a weaker rupee cut the same sales by 27% in dollars", fig=B.ex_currency("en"),
                     cap="The same yearly rupee sales in dollars in 2014 and 2024, with costs in rupees and with costs fixed in dollars "
                         "(illustrative sales).",
                     side=["100 / 61 = $1.64bn and 100 / 84 = $1.19bn: 27% less with no lost customer. Costs in rupees keep a profit; costs "
                           "fixed in dollars turn it into a loss."]),
                dict(case=True, t="Offshoring: a 60% wage gap in India nets a 30% saving after hidden costs",
                     fig=B.ex_offshore("en"),
                     cap="One hour of software engineering, Seattle = 100, moved to India: the quote and the hidden costs added to it "
                         "(illustrative index).",
                     side=["The quote saves 60; coordination, time zones, turnover, IP protection and wage rises take back 30. The decision rests "
                           "on the 30, not the 60."]),
            ],
            trap="Outsourcing and offshoring are different decisions: outsourcing hands the activity to another firm, offshoring moves it to "
                 "another country. And growth alone is not a motive: say what going abroad does to cost, risk or learning, with a number.",
            sm=["Motives: growth and shared fixed costs, location, risk spreading, learning; each with its number.",
                "Risks: political, economic, currency, management, each with its fix; offshoring net of hidden costs."],
            rule="Motive with a number, risk with a fix, offshoring net of hidden costs.",
        )],
    ),
    dict(
        title="The internationalisation matrix: four strategies",
        lead="Two pressures pull in opposite directions; where the industry and each country sit decides which international strategy fits.",
        mini=mini_matrix(),
        gl="Cost pressure × local adaptation: global, multidomestic, transnational, international. Amazon: one global platform, a local store.",
        steps=[dict(
            id="u9-matrix",
            title="Cost pressure against local adaptation",
            kp="A firm abroad faces two opposing <b>pressures</b> from the market: to <b>reduce costs</b> (standard products, scale, cheap "
               "locations) and to <b>adapt locally</b> (tastes, standards, channels, governments). Crossing them gives four international "
               "strategies: <b>international</b> (both low: the parent's product and know-how taken abroad with little change), <b>global "
               "standardisation</b> (cost pressure high), <b>multidomestic</b> (adaptation pressure high) and <b>transnational</b> (both high: "
               "each activity where it works best, some central and some local).",
            fig=B.fig_matrix_frame("en"),
            ft="The framework: cost pressure × pressure for local adaptation",
            side=["The axes are pressures read from the market; the quadrant is the strategy that fits them. The boxes on the right list the "
                  "evidence that raises each pressure."],
            cap="The internationalisation matrix: four strategies placed by the two market pressures, and the signs that raise each one, drawn "
                "without a company.",
            pts=[
                ("Two pressures, read from the market", "Cost pressure is high when the product is close to a commodity, rivals have low-cost "
                 "plants, buyers compare on price and tariffs or transport weigh on the price. Adaptation pressure is high when tastes and needs "
                 "differ, when technical standards, infrastructure and channels differ and when host governments ask for local content. Both are "
                 "facts about the market, read from case evidence, not choices of the firm: the strategy is the choice. The pressures can differ "
                 "from country to country, so the same firm may face a different quadrant in each market."),
                ("Global or multidomestic industry", "The industry sets the starting point. In a global industry a firm's position in one country "
                 "depends on its position in others: a few large rivals compete everywhere with similar products in open markets, and scale "
                 "decides. In a multidomestic industry each country is a separate battlefield with local rivals and closed or different markets. "
                 "Two questions place an industry: is the supply structure global (a few giant players, large economies of scale), and are the "
                 "markets accessible (similar rules, habits and channels)? When the answers differ, the industry sits in between and the "
                 "transnational answer is the natural one."),
                ("International strategy", "With both pressures low, the firm takes the parent's product and know-how abroad with little change "
                 "and runs the countries from headquarters. It is cheap to run and keeps the core competence intact, which works while the product "
                 "is unique enough for customers to accept it as it is. It fails on both sides when the pressures rise: it neither seeks the scale "
                 "and cheapest locations of the global strategy nor adapts like the multidomestic one, and local rivals that fit the market better "
                 "take the customers."),
                ("Global standardisation", "When cost pressure is high and adaptation pressure low, the firm sells a standard product worldwide, "
                 "makes it in a few plants sized for scale in the cheapest locations and decides at the centre. It wins on cost and on uniform "
                 "quality. A standard product alone is not enough: without scale and location economies the strategy is international, not "
                 "global. Its weakness is the opposite situation: where tastes, rules or channels do differ, a single product leaves room for "
                 "rivals that adapt, and a few plants concentrate the exposure to tariffs, transport and currency."),
                ("Multidomestic strategy", "When adaptation pressure is high and cost pressure low, each country adapts products, prices and "
                 "channels and largely decides for itself. It fits markets that differ in taste and regulation and spots local niches early. The "
                 "cost is duplication: each country repeats activities, the firm loses scale and location economies, knowledge moves badly between "
                 "subsidiaries and countries can over-adapt products that did not need it. It breaks when price competition rises, which is why "
                 "multidomestic firms often drift towards the transnational model."),
                ("Transnational strategy", "When both pressures are high, the firm decides activity by activity: some are standardised and "
                 "centralised for scale (platform, core technology, brand), others are adapted locally (range, channel, payment, service), and "
                 "knowledge flows both ways between headquarters and subsidiaries. It is the hardest strategy to coordinate, because managers must "
                 "accept a mix of central and local decisions. In a case, naming the quadrant is not enough: the answer scores when it says which "
                 "activities are standardised, which are adapted, and why."),
            ],
            how=["Place the industry first (global or multidomestic), then each country with evidence on both axes, then compare the strategy the "
                 "firm actually follows with the one the pressures call for: a gap between the two explains the results. Finish with the "
                 "activity-by-activity split."],
            case=dict(name="Amazon in China and India", ctx=[
                "Amazon entered China in 2004 by buying the online bookseller Joyo.com and ran it much like its US store, with the key decisions "
                "taken in Seattle. Chinese shoppers were used to Taobao, where sellers listed for free, buyers chatted with them before buying and "
                "Alipay held the payment until delivery; Alibaba and JD.com took the market, and in 2019 Amazon closed its Chinese domestic "
                "marketplace with a share estimated at under 1%. In India, entered in 2013, it faced the same two high pressures, price-sensitive "
                "buyers and heavy discounting by Flipkart on one side, cash on delivery, many languages and a law allowing foreign firms only a "
                "marketplace on the other, but kept the global platform while adapting the store, and became one of the two market leaders. The "
                "positions on the matrix are read from the case, not measured."]),
            figs=[
                dict(case=True, t="International strategy: a US-style store failed in China; India adapted",
                     fig=B.ex_matrix("en"),
                     cap="The same two high pressures in China and India, the strategy Amazon answered with in each, and the result.",
                     side=["Both countries called for a transnational answer. In China Amazon answered as an international firm, a US store run from "
                           "Seattle; in India it adapted."]),
                dict(case=True, t="Global or multidomestic industry: online retail sits in between",
                     fig=B.ex_industry("en"),
                     cap="The two tests that place an industry, applied to online retail.",
                     side=["A global supply structure (a few giant platforms, scale in software and logistics) meets local markets (rules, "
                           "habits, delivery): the industry sits between the poles."]),
                dict(case=True, t="Transnational strategy: Amazon India shares the platform, adapts the store",
                     fig=B.ex_split("en"),
                     cap="Seven activities of Amazon India placed between standardising globally and adapting locally, with the evidence for each.",
                     side=["Platform, logistics systems and brand promise are shared worldwide; business model, delivery, language and payments "
                           "are Indian. That split is the strategy."]),
            ],
            trap="A standard product does not make a strategy global: without scale and the cheapest locations, exporting the home model "
                 "unchanged is the international strategy. And the axes are market pressures, not choices: the strategy is the firm's answer to them.",
            sm=["Cost pressure × local adaptation: international, global standardisation, multidomestic, transnational.",
                "Place the pressures with evidence, then say what is standardised and what is adapted. Amazon India = transnational."],
            rule="Place the pressures with evidence, then say what you standardise and what you adapt.",
        )],
    ),
    dict(
        title="Entry modes: from exporting to a wholly owned subsidiary",
        lead="More control costs more money and more risk; the right mode depends on what must be protected, how fast and with whose knowledge.",
        mini=mini_entry(),
        gl="Export → licence or franchise → alliance or JV → own subsidiary: more control, more commitment, more risk.",
        steps=[dict(
            id="u9-entry",
            title="Export, licence, joint venture or own subsidiary",
            kp="An <b>entry mode</b> is how a firm serves a foreign market. The course ranks four in rising order of "
               "ownership, control, investment and risk: <b>exporting</b>, <b>contractual agreements</b> (licences and franchises), <b>strategic "
               "alliances and joint ventures</b> and <b>wholly owned subsidiaries</b>, built from scratch "
               "(greenfield) or bought. The mode is chosen country by country, and firms often climb the ladder as they learn.",
            fig=B.fig_entry_frame("en"),
            ft="The framework: the entry-mode ladder and the criteria to compare it",
            side=["Each rung up buys control at the price of commitment and risk; the pills at the top are the criteria for choosing, and payback "
                  "puts a number on the commitment."],
            cap="The four entry modes as a staircase of ownership and control against investment and risk, with the criteria to compare them, "
                "drawn without a company.",
            pts=[
                ("A ladder of control and commitment", "The four modes trade the same two things: the more the firm owns, the more it controls "
                 "its technology, brand and quality, and the more money it commits and stands to lose if the country goes wrong. Moving up also "
                 "means more learning on the ground and more ability to coordinate the country with the rest of the group, which the global and "
                 "transnational strategies need. There is no best rung in general, only the best one for what must be protected in this "
                 "country, and a firm can stand on different rungs in different countries at the same time."),
                ("Exporting", "Exporting sells from home, directly or through local agents and distributors. It needs little investment, keeps "
                 "production at home with its scale and experience economies and lets the firm test a market before committing; for a first step "
                 "abroad it is the usual mode. Its limits are transport costs and trade barriers, which can price the product out, and dependence "
                 "on agents who know the customers better than the exporter does and may serve rivals too."),
                ("Licences and franchises", "A licence lets a local firm use a technology or a brand in return for a royalty; a franchise adds "
                 "the whole business method and strict standards, and is common in services. Both are fast and cheap, since the partner invests "
                 "and carries most of the risk. The price is control: the firm cannot coordinate the country with the rest of its network, gives "
                 "up scale and location economies and risks training a future rival, which is why firms whose advantage is a technology or an "
                 "integrated system rarely license it."),
                ("Alliances and joint ventures", "In a joint venture two firms own a new company together; an alliance is a looser agreement to "
                 "cooperate. The partner brings local knowledge, permits, a network and political cover, and shares the cost and the risk; in some "
                 "countries the law makes a local partner the only way in. Control is shared by contract, so standards cannot be imposed "
                 "unilaterally, and the partners' goals drift apart over time: many joint ventures end with one partner buying out the other or "
                 "with a split."),
                ("Wholly owned subsidiaries", "An own subsidiary gives full control of technology, brand and quality and lets the firm coordinate "
                 "the country with its global network. Built from scratch (greenfield), it is slow but fits the firm's own model exactly; bought, "
                 "it is fast and brings customers, staff and know-how, but at a premium and with a culture and assets that may not fit. It is the "
                 "most expensive and riskiest mode, since all the capital is at stake if the country fails."),
                ("Choosing, with numbers", "The choice follows from a few questions: what must be protected (technology, brand and quality call "
                 "for control), how fast the firm must move (buying is the fastest route), how much local knowledge it lacks (a partner or an "
                 "acquisition supplies it), what the law allows and what tariffs do to exporting. CAGE distance feeds the answer, since a "
                 "far country raises the value of local knowledge. Then put numbers on the commitment: initial investment, payback and the margin "
                 "needed to reach it."),
            ],
            how=["For each country, name the mode, justify it with control, commitment, speed, local knowledge and risk, and check what the law "
                 "and tariffs allow. Then add the payback of the investment, and say whether the mode or the strategy is to blame when results "
                 "disappoint."],
            case=dict(name="Amazon in emerging markets", ctx=[
                "Amazon has used every rung of the ladder. In China it bought the online bookseller Joyo.com in 2004, opened a store on Alibaba's "
                "Tmall in 2015 and, after closing its domestic marketplace in 2019, kept selling imported goods to Chinese shoppers across the "
                "border. In India, where foreign e-commerce firms may run only a marketplace and not sell their own stock, it built Amazon.in from "
                "scratch in 2013 and formed a joint venture with Catamaran Ventures that owned Cloudtail, for years its largest seller, until rule "
                "changes led to its end in 2022. In the Gulf it bought Souq.com in 2017, relaunched it as Amazon.ae in 2019 and used it to enter "
                "Saudi Arabia and Egypt. The ratings and the payback figures on the slides are illustrative."]),
            figs=[
                dict(case=True, t="A ladder of control and commitment: a different rung in each country",
                     fig=B.ex_entry_ladder("en"),
                     cap="Amazon's entries in China, India and the Gulf on a timeline, each move coloured by its rung of the ladder.",
                     side=["China went from an acquisition to a store on Tmall to cross-border sales; India was built under its law, with a joint venture; "
                           "the Gulf was bought, then extended."]),
                dict(case=True, t="Choosing the mode: Indian law set the model; speed made Amazon buy",
                     fig=B.ex_entry_compare("en"),
                     cap="Amazon's three main entries rated on the five criteria, with a verdict (ratings read from the case).",
                     side=["China shows that the mode is not the strategy: buying Joyo.com gave speed and know-how, but running it like the US "
                           "store wasted both."]),
                dict(case=True, t="Payback: India's $5bn needs $10bn of sales a year at a 5% margin",
                     fig=B.ex_payback("en"),
                     cap="Cumulative profit on the $5bn pledged for India at two margins on $10bn of yearly sales (illustrative).",
                     side=["$5bn / 10 = $0.5bn a year, which at a 5% margin needs $10bn of sales and at 2% needs $25bn. The margin, not the "
                           "sales, decides the payback."]),
            ],
            trap="A firm going abroad for the first time normally starts by exporting, which is cheap and keeps control, not with a subsidiary or "
                 "a joint venture. And the right mode cannot save the wrong strategy: a fast acquisition run like the home business wastes the "
                 "speed and local knowledge it bought.",
            sm=["Export → licence or franchise → alliance or joint venture → own subsidiary: more control, commitment and risk.",
                "Choose by what must be protected, speed, local knowledge and the law; then add the payback."],
            rule="Compare modes on control, commitment, speed and risk, then add the payback.",
        )],
    ),
    dict(
        title="CAGE: how far away is the new country?",
        lead="Distance between two countries is cultural, administrative, geographic and economic; a map shows only one of the four.",
        mini=mini_cage(),
        gl="Cultural, administrative, geographic, economic distance between two countries; which one bites depends on the industry.",
        steps=[dict(
            id="u9-cage",
            title="The four distances of CAGE",
            kp="<b>CAGE</b> measures the distance between a home and a host country on four dimensions: <b>cultural</b> (language, religion, "
               "social norms, trust), <b>administrative</b> (trade blocs, currency, legal system, political ties or hostility), <b>geographic</b> "
               "(physical distance, borders, transport, time zones) and <b>economic</b> (income, the cost and quality of resources, "
               "infrastructure). A large market that is far on the dimension that matters for the industry can be worth less than a small, close one.",
            fig=B.fig_cage_frame("en"),
            ft="The framework: four distances between a pair of countries",
            side=["Read each row twice: what makes the distance grow, and which industries it hurts most. The same pair can be close on one row "
                  "and far on another."],
            cap="The CAGE framework: the four distances, what increases each and the industries each hurts most, drawn without a company.",
            pts=[
                ("Distance belongs to a pair", "CAGE does not rate how attractive a country is; it measures how far it is from a given home "
                 "country, so the same market is close for one firm and far for another. Distance has a cost: it lowers trade and investment "
                 "between countries and raises the cost of serving them, so market size must be discounted by distance before countries are "
                 "compared. The scoring is always for a pair and always with evidence: home → host, one row per dimension."),
                ("Cultural distance", "Cultural distance grows with different languages, religions, ethnic groups and social norms, and with a "
                 "lack of networks and trust between the two countries. It hurts products with a high language content (media, software "
                 "interfaces), products tied to national identity (food, drink) and any purchase that depends on trust, such as paying a distant "
                 "seller in advance. It is reduced by translating and localising, hiring local managers and building trust step by step."),
                ("Administrative distance", "Administrative distance comes from the absence of a shared trade bloc, currency, legal system or "
                 "political ties, and from hostile or weak institutions. It hurts most where governments see an industry as strategic and protect "
                 "it: energy, telecoms, finance, data and platforms. It is the distance a firm controls least, since the rules can change after "
                 "the investment is made, which links it to political risk and to the choice of entry mode."),
                ("Geographic distance", "Geographic distance is more than kilometres: borders, the quality of transport and communications, the "
                 "size of the country and its time zones all count. It hurts goods with a low value-to-weight ratio, fragile or perishable goods "
                 "and services that must be delivered on the spot, and it raises the cost of supervising operations. It is overcome by producing "
                 "or stocking locally, building logistics networks and running operations from within the region."),
                ("Economic distance", "Economic distance reflects differences in income per head, in the cost and quality of resources and in "
                 "infrastructure. It hurts products whose demand depends on income and business models built for rich customers, who buy bigger "
                 "baskets and pay by card. It is the one distance that can also attract: cost arbitrage, the search for cheaper labour and "
                 "resources, seeks economic distance on purpose, which is the logic of offshoring."),
                ("Which distance bites", "The four distances do not weigh the same in every industry, so the analysis ends by naming the one or "
                 "two that matter for this business and how the strategy will overcome them. A firm can shorten a distance (adapt the product, "
                 "take a partner, build local logistics) or choose countries where it is small, which is the logic of going regional first. A number "
                 "makes the argument: the extra days of delivery, the months of licensing, the share of income a purchase takes."),
            ],
            how=["Score the pair on the four rows with evidence, say which distances bite for this industry and put a number on at least one; then "
                 "say what the firm changes to shorten each distance, or why it should choose a closer country."],
            case=dict(name="Amazon in India and China", ctx=[
                "From Seattle, India and China are far on almost every distance. India has 22 official languages and many first-time online "
                "buyers wary of paying in advance; its rules let foreign e-commerce firms run only a marketplace and were tightened in 2019; it is "
                "a vast country with uneven roads and addresses; and its income per head is about a thirtieth of the American one, with few credit "
                "cards. China's distance was above all cultural and administrative: shoppers used to chatting with sellers and browsing for "
                "entertainment, internet rules of its own and strong local champions. Amazon answered India's distances one by one, with Indian "
                "languages, cash on delivery, its own delivery network and corner shops as pickup points, while in China it ran a store designed "
                "for American buyers. Income figures are rounded; the scores are read from the case."]),
            figs=[
                dict(case=True, t="Distance belongs to a pair: US → India is far on three, US → China on two",
                     fig=B.ex_cage_grid("en"),
                     cap="CAGE profiles of the pairs US → India and US → China: the further from the centre, the greater the distance (scores read from "
                         "the case).",
                     side=["For online retail the rules (A) and shopping habits (C) bite hardest in both; economic distance (E) sets India apart: price, "
                           "basket and payment."]),
                dict(case=True, t="Economic distance: a $20 purchase weighs 33 times more in India",
                     fig=B.ex_cage_econ("en"),
                     cap="Income per head in 2023 and the share of a day's income that the same $20 purchase takes (rounded figures).",
                     side=["82,000 / 365 = $225 a day in the US against $6.85 in India: 20 / 225 = 0.09 days and 20 / 6.85 = 2.9 days, about "
                           "33 times more."]),
                dict(case=True, t="Which distance bites: Amazon shortened each one in India, step by step", fig=B.ex_cage_fix("en"),
                     cap="Amazon India's main changes from 2013 to 2020, each on the lane of the CAGE distance it shortened.",
                     side=["Each distance needed its own move, over seven years: languages for C, a compliant marketplace for A, local shops for G, payments "
                           "and price for E."]),
            ],
            trap="CAGE measures the distance between two countries, not how attractive one country is: always name the pair. And economic "
                 "distance is not always a cost: offshoring seeks it on purpose.",
            sm=["Cultural, administrative, geographic and economic distance, scored for a pair of countries.",
                "Say which distance bites for the industry and how it is shortened; put a number on one."],
            rule="Score the four distances for the pair, then say which ones matter for this industry.",
        )],
    ),
    dict(
        title="ADDING: does going abroad create value?",
        lead="Selling more abroad is not the same as creating value; the ADDING scorecard checks the six ways an international move can pay.",
        mini=mini_adding(),
        gl="Adding volume, Decreasing costs, Differentiating, Improving industry, Normalising risk, Generating knowledge.",
        steps=[dict(
            id="u9-adding",
            title="The ADDING value scorecard",
            kp="<b>ADDING</b> tests whether going abroad creates value, not just sales. Value = volume × (willingness to pay − cost), adjusted "
               "for risk and for what the firm learns, and each letter moves one term: <b>A</b>dding volume, <b>D</b>ecreasing costs, "
               "<b>D</b>ifferentiating (a higher willingness to pay), <b>I</b>mproving industry attractiveness, <b>N</b>ormalising risk and "
               "<b>G</b>enerating knowledge. A move that only adds volume at a negative margin destroys value.",
            fig=B.fig_adding_frame("en"),
            ft="The framework: six letters, each moving one term of value",
            side=["The equation says which term each letter moves; the column on the right is the test that proves the letter in a case. A "
                  "letter without its test scores nothing."],
            cap="The ADDING value scorecard: the value equation, the six letters, the term each moves and the test that proves it, drawn "
                "without a company.",
            pts=[
                ("Value, not volume", "Going abroad always adds sales; the question is whether it adds value. The equation makes the point: "
                 "volume multiplies the margin, so more units at a negative margin multiply a loss. Risk and knowledge sit outside the bracket "
                 "because they change the value of future profits rather than today's. A credible scorecard scores each letter with evidence, finds "
                 "two or three strong ones and says which are weak; a scorecard with all six letters high is a sign that the analysis has not been "
                 "done."),
                ("Adding volume", "More countries mean more units over which the business model earns its margin. The test is that each extra "
                 "unit leaves a positive margin: volume is value only when the price exceeds the cost of serving the new customers, including the "
                 "cost of reaching them in a distant market. Fast growth in a market where the firm loses money on each order adds volume "
                 "and subtracts value, so this letter is always read together with the others."),
                ("Decreasing costs", "Volume lowers costs when fixed costs (development, technology, purchasing, brand) are shared across more "
                 "countries, and when activities move to cheaper locations. The test is a lower cost per unit. It fails when each new "
                 "country needs its own assets, such as a local network, adapted products or separate teams, so that every market carries its own "
                 "fixed costs and the scale economy never arrives."),
                ("Differentiating", "Going abroad can raise the willingness to pay when the firm's brand, quality or trust is worth more where "
                 "local offers are weaker, or when local adaptation makes the product fit better. The test is a premium price or a share gain that "
                 "rivals cannot match. It fails when the firm's uniqueness is not relevant to local buyers, which is what the RATs test checks."),
                ("Improving industry attractiveness", "Going abroad can improve the industry itself: more bargaining power over suppliers "
                 "or buyers and less rivalry, for example when a few global players meet in many markets and avoid price wars, since an attack in "
                 "one country invites a reply in another. The test is evidence of softer rivalry or better terms after the move. It is weak when "
                 "the move only adds one more rival to a crowded market, which raises rivalry instead of lowering it."),
                ("Normalising risk", "Normalising risk means steadier profits for the group, because the countries' economies and currencies do "
                 "not move together and a bad year in one is offset by a good year in another. The test is group profits that vary less than "
                 "those of any single country. It is the letter most often claimed and least often true, since an emerging market usually adds "
                 "political, currency and regulatory risk to the group rather than spreading it."),
                ("Generating knowledge", "Operating abroad teaches the firm things it can use elsewhere: new products, cheaper processes, ways of "
                 "serving low-income customers. The test is evidence that the learning is used in other countries, not just acquired; it is the "
                 "letter behind reverse innovation and behind the transnational strategy, where knowledge flows both ways. It is a "
                 "real source of value, but slow and hard to measure, so it cannot justify a move on its own."),
            ],
            how=["Go letter by letter with case evidence and, where possible, one number per letter; then say which two or three letters the "
                 "strategy is built on. The scorecard also points back to the matrix: decreasing costs leans global, differentiating through "
                 "local fit leans multidomestic, knowledge flowing both ways leans transnational."],
            case=dict(name="Amazon in India and China", ctx=[
                "Amazon's two big emerging-market bets give opposite scorecards. In India it reached hundreds of millions of potential buyers, "
                "built trust with genuine products, reliable delivery and Prime, launched in 2016 at an Indian price, and learnt how to serve "
                "customers who pay in cash and speak many languages; but it fights Flipkart and Reliance with heavy discounts, its Indian units "
                "have reported large losses, and it had to build delivery and payments from scratch. In China it never passed a small share of the "
                "market against Alibaba and JD.com and in 2019 closed its domestic marketplace, while keeping the activities that did create value: "
                "imported goods sold across the border, Chinese sellers supplying its stores abroad, and its AWS cloud business. The scores and the "
                "per-order figures are illustrative."]),
            figs=[
                dict(case=True, t="The scorecard: India rests on three strong letters, China on none",
                     fig=B.ex_adding_score("en"),
                     cap="ADDING scores from 1 to 5 for Amazon India and for Amazon China up to 2019; the dashed line marks a strong letter (scores read "
                         "from the case).",
                     side=["India's case stands on volume, trust and learning and is weak on cost, industry and risk. China has no strong letter: its "
                           "domestic marketplace closed in 2019."]),
                dict(case=True, t="Adding volume: at −₹10 an order, more orders only add loss",
                     fig=B.ex_adding_order("en"),
                     cap="Revenue and cost of one marketplace order in India, today and with a bigger, prepaid basket on denser routes "
                         "(illustrative rupees).",
                     side=["At ₹105 against ₹115 every order loses ₹10. A ₹700 prepaid basket on denser routes earns +₹40: value comes from the "
                           "margin, then volume multiplies it."]),
                dict(case=True, t="Value, not volume: in China Amazon closed one activity and kept three",
                     fig=B.ex_adding_china("en"),
                     cap="Amazon's four activities in China, the ADDING reading of each and the 2019 decision.",
                     side=["ADDING can be run on each activity, not only on the country: the domestic marketplace failed A, D and I, while "
                           "cross-border trade and Chinese sellers kept adding value."]),
            ],
            trap="Adding volume is not adding value: growth at a negative margin destroys it. And normalising risk is rarely true for an emerging "
                 "market, which adds risk to the group instead of spreading it.",
            sm=["A volume, D cost, D willingness to pay, I industry, N risk, G knowledge; value = volume × (WTP − cost), ± risk, + knowledge.",
                "Score each letter with evidence; Amazon India rests on A, D (trust) and G."],
            rule="Score each letter with evidence; value needs margin, not just volume.",
        )],
    ),
    dict(
        title="Regional or global? RATs, CATs and staying close",
        lead="Distance still matters: most firms win region by region, and only capabilities that travel justify going far.",
        mini=mini_regional(),
        gl="Regional first; take abroad what is relevant, appropriable and transferable; buy what is complementary.",
        steps=[dict(
            id="u9-regional",
            title="Regional versus global, and whether your capabilities travel",
            kp="Going global quickly is rarely wise: distance still matters, and <b>trade blocs</b> cut tariffs and align rules inside a region, "
               "so most large firms make most of their sales in their <b>home region</b>. Before going far, the firm tests what it takes abroad "
               "(are its capabilities <b>Relevant, Appropriable and Transferable</b>, RATs, in the new market?) and what it obtains there through "
               "a partner or an acquisition (is it <b>Complementary, Appropriable and Transferable</b>, CATs?).",
            fig=B.fig_regional_frame("en"),
            ft="The framework: regional first, then RATs and CATs",
            side=["The rings show where sales usually sit; the two tests decide whether a capability justifies going further out, and the red "
                  "pills say what to do when one fails."],
            cap="Regional versus global, with the RATs test for what the firm takes abroad and the CATs test for what it obtains there, drawn "
                "without a company.",
            pts=[
                ("Regional before global", "Countries in the same region share more language, culture, legal systems, infrastructure and income "
                 "levels, so they are closer on every CAGE distance and cheaper to serve. That is why most large firms sell mainly in their "
                 "home region, and why truly global firms, with balanced sales across the Americas, Europe and Asia, are a small minority. Going "
                 "regional first lets a firm learn abroad at low distance before taking its model to markets where every distance is high."),
                ("Trade blocs", "Free-trade areas and customs unions, such as the European Union, the USMCA between the United States, Mexico "
                 "and Canada, Mercosur or ASEAN, remove tariffs and align standards among their members, which shortens administrative distance "
                 "inside the bloc and lengthens it towards outsiders. A plant or a hub inside a bloc can serve the whole region, so blocs shape "
                 "both where a firm enters and in what order. They also raise the stakes of choosing a base: a firm outside the bloc pays the "
                 "tariffs its regional rivals do not."),
                ("RATs: what the firm takes abroad", "A capability that wins at home only creates value abroad if it passes three tests. "
                 "Relevant: local customers value what it delivers. Appropriable: the firm, not a partner or a copycat, captures the profit it "
                 "generates. Transferable: it can be moved without losing its value, which is easy for software and brands and hard for networks, "
                 "relationships and know-how held by people. The tests are run only on the few capabilities behind the home advantage, not on "
                 "everything the firm does."),
                ("CATs: what the firm gets abroad", "When the capability comes from abroad, through a partner or an acquisition, the tests change. "
                 "Complementary: it fills a gap the firm cannot fill alone, such as customers, local knowledge or permits. Appropriable: the firm "
                 "can keep the value, which is easier with ownership than with a partner who can walk away or a platform that keeps the customers. "
                 "Transferable: it can be used in other countries of the group. CATs is the test behind choosing between alliances and "
                 "acquisitions on the entry-mode ladder."),
                ("When a capability fails a test", "A failed test is a decision, not a verdict. A capability that is not relevant must be adapted "
                 "or the market avoided; one that is not appropriable must be protected by ownership or by contract; one that is not transferable "
                 "must be rebuilt in the new country, and the plan must budget the time and money that takes. An acquisition is often the shortcut "
                 "for capabilities that cannot be moved, provided the acquired assets pass the CATs test themselves."),
            ],
            how=["Build the regional argument with distance and trade blocs, then run RATs on the two or three capabilities that make the firm win "
                 "at home and CATs on what partners or acquisitions bring; finish with what must be adapted, protected or rebuilt."],
            case=dict(name="Amazon abroad", ctx=[
                "Twenty-five years after its first stores abroad, Amazon still makes most of its sales at home: in 2023 its North America segment "
                "brought about 61% of net sales, the International segment about 23% and AWS, the cloud business, about 16%. Rich markets with "
                "high incomes and card payments came first (the United Kingdom and Germany in 1998, France and Japan in 2000, Italy and Spain in "
                "2010–11), while emerging markets far on every distance came through other routes: China in 2004 by acquisition, India in 2013, the "
                "Gulf in 2017 through Souq.com, then Saudi Arabia and Egypt in 2020–21. Its technology platform and its promise of genuine goods "
                "delivered on time travelled everywhere, but each country needed its own warehouses and delivery network, and its US-style store "
                "and card payments did not fit India or China. Abroad it bought Souq.com, formed a joint venture that owned a large Indian seller "
                "and opened a store on Alibaba's Tmall. Segment shares are rounded."]),
            figs=[
                dict(case=True, t="Regional before global: North America still brings 61% of Amazon's sales",
                     fig=B.ex_regional("en"),
                     cap="Amazon's 2023 net sales by segment and the years of its main entries abroad.",
                     side=["Rich markets came first; emerging markets, far on every distance, came later and often by acquisition. After 25 years "
                           "abroad, North America still dominates."]),
                dict(case=True, t="RATs: the platform travels; delivery is rebuilt, the US store adapted",
                     fig=B.ex_rats("en"),
                     cap="The RATs test for four Amazon capabilities, with the action each result calls for.",
                     side=["The platform passes all three tests; logistics fails “transferable” and is rebuilt country by country; the US store "
                           "fails “relevant” and had to be adapted."]),
                dict(case=True, t="CATs: Souq.com passed all three; the JV and Tmall failed “appropriable”",
                     fig=B.ex_cats("en"),
                     cap="The CATs test for three things Amazon obtained abroad, with the outcome of each.",
                     side=["Ownership made Souq's customers and sellers Amazon's own; in the joint venture and on Tmall the partner kept control or "
                           "the customers, so the value could not be kept."]),
            ],
            trap="Do not run the tests on every capability, only on the few behind the home advantage. And a capability that fails "
                 "“transferable” is not useless abroad: it has to be rebuilt locally, and the plan must budget for it.",
            sm=["Regional first: distance and trade blocs make the home region cheaper to serve; truly global firms are rare.",
                "RATs for what the firm takes abroad, CATs for what it gets there; adapt, protect or rebuild what fails."],
            rule="Take abroad only what passes RATs; budget to rebuild what does not.",
        )],
    ),
]

EXS = [
    ("Cantábrica Conservas (fictional) sells canned fish in Mexico for MXN 180m a year at 21 pesos per euro; all its costs are in euros "
     "(€7.2m). What happens to its profit if the euro rises to 24 pesos, and how could it protect itself?",
     "<p>Today: 180 / 21 = €8.57m of sales; profit = 8.57 − 7.2 = <b>€1.37m</b>.</p><p>At 24 pesos: 180 / 24 = €7.50m; profit = 7.50 − 7.2 = "
     "<b>€0.30m</b>, a fall of 78% with the same customers and volumes.</p><p>Protection: forward contracts for the next 12 months; a natural "
     "hedge by moving some costs to pesos (local packaging, a local distributor paid in pesos); prices revised in pesos when the currency moves.</p>"),
    ("Lumen Óptica (fictional) makes a lens housing for €40 in Spain. An Asian supplier quotes €26, half of it labour. Freight and tariffs add "
     "€4, extra inventory for an 8-week longer lead time €1.20, quality audits and IP protection €1.50 and coordination €1.00. Local wages rise "
     "12% a year. Is offshoring worth it over three years?",
     "<p>Year 1: 26 + 4 + 1.20 + 1.50 + 1.00 = <b>€33.70</b>, a saving of €6.30 (16%), not the 35% the quote suggests (14 / 40).</p>"
     "<p>Year 3: labour 13 × 1.12² = €16.31, so the quote becomes €29.31 and the total <b>€37.01</b>: the saving falls to €2.99 (7%).</p>"
     "<p>Conclusion: a thin, shrinking saving that adds slower response and IP risk. Look first at nearshoring or automation in Spain.</p>"),
    ("Hidrovalle (fictional) makes industrial water pumps (70% of sales: standard products, German and Chinese rivals, buyers who compare on "
     "price) and a garden range for consumers (30%: different tastes, plugs and retail channels in each country). Which international strategy "
     "fits each business?",
     "<p><b>Industrial pumps</b>: cost pressure high, local adaptation low → <b>global standardisation</b>: one range, two plants sized for scale, "
     "global sourcing, central decisions.</p><p><b>Garden range</b>: adaptation high, cost pressure medium → <b>multidomestic</b>, or "
     "transnational if motors and electronics can be shared: common modules from the central plant, local design, packaging and channels.</p>"
     "<p>The strategy is chosen per business, not for the whole group: the two can coexist.</p>"),
    ("Alba Moda (fictional) wants to enter Colombia, with expected sales of €10m in year 3 and a 12% operating margin in its own stores. "
     "Options: (a) franchise, with a 6% royalty on sales and no investment; (b) a 50/50 joint venture with a local retailer, €3m of investment "
     "for its half; (c) an own subsidiary, €8m. Compare yearly profit in year 3 and payback.",
     "<p>(a) Franchise: 6% × €10m = <b>€0.6m</b> a year with no capital at risk.</p><p>(b) JV: 50% × 12% × €10m = <b>€0.6m</b>; payback "
     "3 / 0.6 = 5 years.</p><p>(c) Own subsidiary: 12% × €10m = <b>€1.2m</b>; payback 8 / 1.2 = 6.7 years.</p><p>The franchise earns as much "
     "as the JV without capital but gives up control of brand and store experience; the subsidiary doubles profit at the highest risk. For a "
     "fashion brand, a staged route fits: a JV or franchise to learn the market, with an option to buy control in year 4 or 5.</p>"),
    ("A Spanish online grocer (fictional) hesitates between Portugal and Mexico. Use CAGE to compare them for this business.",
     "<p><b>Cultural</b>: Mexico closer in language, Portugal close in habits; roughly even. <b>Administrative</b>: Portugal shares the EU single "
     "market and the euro; Mexico has its own rules and currency. <b>Geographic</b>: Lisbon is about 500 km from Madrid against about 9,000 km "
     "for Mexico City, decisive for perishables and for running a delivery network. <b>Economic</b>: similar incomes and infrastructure with "
     "Portugal; larger differences with Mexico.</p><p>For an online grocer, geographic and administrative distance dominate: <b>Portugal "
     "first</b>, even if Mexico is a bigger market.</p>"),
    ("Single choice (course question): a domestic company expanding abroad for the first time normally (a) sets up a foreign subsidiary to keep "
     "its home standards; (b) starts with licences or franchises; (c) starts with low-risk, controlled exporting; (d) forms a joint venture "
     "with a well-known foreign producer.",
     "<p><b>(c)</b>. Exporting needs little investment, keeps production and control at home and teaches the firm about the market before it "
     "commits more. Subsidiaries and joint ventures come later, as knowledge and volume grow; licences give up control over the technology from "
     "the start.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u9-motives': 'A firm goes abroad to grow and spread fixed costs, to optimise where each activity is done, to spread risk and to learn. Against them stand political, economic, currency and management risks; offshoring savings must be netted of hidden costs.',
    'u9-matrix': 'Abroad, a firm faces pressure to cut costs and pressure to adapt locally. Crossing them gives four strategies: international (both low), global standardisation, multidomestic and transnational (both high).',
    'u9-entry': 'An entry mode is how a firm serves a foreign market. In rising ownership, control, investment and risk: exporting, contracts (licence, franchise), alliances and joint ventures, wholly owned subsidiaries (greenfield or acquired).',
    'u9-cage': 'CAGE measures the distance between home and host country in four dimensions: cultural, administrative, geographic and economic. A large market far on the dimension that matters can be worth less than a small, close one.',
    'u9-adding': 'ADDING tests whether going abroad creates value, not just sales: value = volume × (willingness to pay − cost), adjusted for risk and learning. Each letter moves one term; volume at a negative margin destroys value.',
    'u9-regional': 'Distance still matters and trade blocs favour the region, so most large firms sell mostly at home. Before going far, test what you take abroad (RATs: relevant, appropriable, transferable) and what you obtain there (CATs: complementary, appropriable, transferable).',
}
