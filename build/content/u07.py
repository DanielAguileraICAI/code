"""Unit 7: growth. Ansoff, vertical integration and transaction costs, diversification and parenting, build/ally/buy, M&A, restructuring and exit."""
from svg import Svg, C
import bilingual.u07 as B

N = 7
TITLE = "Growth: Ansoff, integration, diversification and M&A (M5, Disney)"
SHORT = "Corporate strategy"

INTRO = [
    'Unit 7 is corporate strategy: which businesses to be in and how to get there. It covers the direction of growth (Ansoff), the boundaries of the firm (vertical integration, diversification) and the method (internal growth, alliances, M&A), ending with restructuring and exit.',
    'The case is Disney: related diversification, market development abroad, Pixar, Marvel, Lucasfilm and Fox, and streaming with Disney+.',
    'In the exam it answers how to grow, whether to integrate, build, ally or buy, what to pay for an acquisition and what to do with a loss-making division.',
]

KEYWORDS = [
    ("Corporate strategy", "decides which businesses the firm competes in and how they create more value together than apart (synergy)."),
    ("Ansoff matrix", "four growth directions: market penetration, product development, market development and diversification."),
    ("Vertical integration", "doing in-house what suppliers (backward) or customers (forward) did; it pays when transaction costs exceed administration costs."),
    ("Related diversification", "new businesses that share resources or activities with the current ones: economies of scope and market power."),
    ("Parenting", "how a corporate centre adds value to unrelated businesses: central functions, restructuring and portfolio management."),
    ("Merger and acquisition", "external growth by combining with or buying another firm, usually paying a premium above 30%."),
    ("Strategic alliance", "cooperation between firms that keep their legal identity: contracts, franchise, licence, subcontracting, spin-off, consortium, joint venture."),
    ("Restructuring", "redefining the firm's scope: restructuring assets, capital or management, or exiting by sale, harvest or liquidation."),
]

SM_BIG = dict(
    title="Answering “how should it grow?”",
    sm=[
        "<b>Direction</b>: place each option in the Ansoff matrix and size the growth gap each one closes.",
        "<b>Boundaries</b>: make or buy by comparing transaction and administration costs; related before unrelated diversification.",
        "<b>Method</b>: build, ally or buy, by speed, control, cost, integration risk and reversibility.",
        "<b>If buying</b>: premium below net synergies; list the risks; control at 50% and 80%.",
        "<b>What to drop</b>: fix assets, capital or management, or exit by sale, harvest or liquidation.",
    ],
    rule="Where to grow → where to draw the firm's boundary → build, ally or buy → what it is worth.",
)


# ------------------------------------------------------------------ 7.1 Ansoff

def mini_ansoff():
    s = Svg(200, 110, "Three rising steps: penetration, product or market development, diversification; risk rises with each step.")
    steps = [(6, 76, 60, 28, "Penetration", "green"), (70, 52, 60, 52, "Product or\nmarket dev.", "blue"), (134, 28, 60, 76, "Diversifi-\ncation", "orange")]
    for x, y, w, h, t, tone in steps:
        s.rect(x, y, w, h, fill=C[tone + "_s"], stroke=C[tone], rx=4)
        s.text(x + w / 2, y + 15, t, size=9, bold=True, color=tone, valign="top" if False else "baseline")
    s.arrow(14, 62, 124, 16, color="red", sw=1.4)
    s.text(46, 30, "risk ↑", size=10, color="red", bold=True)
    return s.render()

def mini_integration():
    s = Svg(200, 110, "A supplier, the firm and a distributor in a row; an arrow back to the supplier is backward integration, an arrow on to the distributor is forward integration.")
    for x, t, tone in [(6, "Supplier", "grey"), (72, "Firm", "solid_blue"), (138, "Distributor", "grey")]:
        s.box(x, 42, 56, 26, t, tone=tone, size=9.5, rx=5, pad=2, bold=tone != "grey")
    s.arrow(92, 40, 36, 40, color="orange", curve=20, sw=1.5)
    s.text(64, 14, "backward", size=9.5, color="orange", bold=True)
    s.arrow(108, 70, 164, 70, color="green", curve=20, sw=1.5)
    s.text(136, 104, "forward", size=9.5, color="green", bold=True)
    return s.render()

def mini_divers():
    s = Svg(200, 110, "Inverted U: performance rises from a single business to related diversification and falls with unrelated diversification.")
    s.line(20, 90, 194, 90, color="muted")
    s.line(20, 90, 20, 6, color="muted")
    s.vtext(11, 48, "performance", size=9, color="muted", bold=False)
    s.path("M24,84 Q100,-10 186,70", color="blue", sw=2)
    s.circle(31.6, 75, 4, tone="solid_blue")
    s.circle(102.5, 33.5, 4.5, tone="solid_green")
    s.circle(177.4, 62.4, 4, tone="solid_orange")
    s.text(34, 103, "single", size=9.5, color="muted")
    s.text(102, 103, "related", size=9.5, color="green", bold=True)
    s.text(170, 103, "unrelated", size=9.5, color="orange", bold=True)
    return s.render()

def mini_modes():
    s = Svg(200, 110, "A growth need splits into three routes: build, ally or buy.")
    s.box(4, 40, 58, 30, "growth\nneed", tone="grey", size=9.5, rx=5, pad=2)
    for i, (t, sub, tone) in enumerate([("Build", "slow, own", "blue"), ("Ally", "shared", "purple"), ("Buy", "fast, premium", "orange")]):
        y = 4 + i * 36
        s.box(100, y, 96, 30, sub, title=t, tone=tone, size=9, title_size=10, rx=5, pad=2)
        s.arrow(63, 55, 98, y + 15, color="muted", sw=1.2)
    return s.render()

def mini_ma():
    s = Svg(200, 110, "Two bars: net synergies worth 27.5% of the target's value against a 35% premium paid; the gap destroys value.")
    base = 92
    for x, v, lab, tone in [(18, 27.5, "synergies", "green"), (78, 35, "premium", "orange")]:
        col = C[tone]
        s.rect(x, base - v * 2, 40, v * 2, fill=col, stroke=col, rx=3, opacity=0.85)
        s.text(x + 20, base - v * 2 - 4, ("%g%%" % v), size=9.5, bold=True)
        s.text(x + 20, base + 12, lab, size=9.5, color="muted")
    s.line(8, base, 126, base, color="muted")
    s.line(58, base - 55, 118, base - 55, color="red", dash="3 2")
    s.text(160, 36, "premium", size=9.5, color="red", bold=True)
    s.text(160, 48, "> synergies", size=9.5, color="red", bold=True)
    s.text(160, 64, "= value", size=9.5, color="red", bold=True)
    s.text(160, 76, "destroyed", size=9.5, color="red", bold=True)
    return s.render()

def mini_restr():
    s = Svg(200, 110, "A loss-making business forks into two options: fix it (assets, capital, management) or exit it (sale, harvest, liquidation).")
    s.box(4, 38, 62, 34, "loss-making\nunit", tone="grey", size=9.5, rx=5, pad=2)
    s.box(96, 6, 100, 44, "assets; capital; management", title="Fix", tone="blue", size=9, title_size=10, rx=5, pad=3)
    s.box(96, 60, 100, 44, "sale; harvest; liquidation", title="Exit", tone="red", size=9, title_size=10, rx=5, pad=3)
    s.arrow(67, 50, 94, 30, color="blue", sw=1.3)
    s.arrow(67, 62, 94, 80, color="red", sw=1.3)
    return s.render()


CHAPTERS = [
    dict(
        title="Where to grow: Ansoff's product–market matrix",
        lead="Growth goes in four directions depending on whether the product and the market are new; risk rises as you move away from what you know.",
        mini=mini_ansoff(),
        gl="Same or new product × same or new market: risk rises as the company moves away from what it knows.",
        steps=[dict(
            id="u7-ansoff",
            title="Four growth directions and the growth gap",
            kp="Ansoff's matrix answers the first question of corporate strategy: <b>in which direction to grow</b>. It "
               "crosses <b>existing or new products</b> with <b>existing or new markets</b>. Three cells are expansion, <b>market "
               "penetration</b>, <b>product development</b> and <b>market development</b>; the fourth, <b>diversification</b>, "
               "means new products for new markets. Risk and the need for new capabilities rise as the firm moves away from cell 1, and the "
               "<b>growth gap</b> shows how far the safer cells can take it.",
            fig=B.fig_ansoff_frame("en"),
            ft="The framework: product × market, and the growth gap",
            side=["The matrix names the direction of each move; the bars add what the three expansion cells bring and leave the gap that only a "
                  "riskier move or a lower target can close."],
            cap="Ansoff's four directions and the growth gap, drawn without figures: the case below places a real company in every cell and sizes its gap.",
            pts=[
                ("Two questions, four directions", "Every growth option answers two questions: a product the firm already makes or a new one, to customers it already "
                                                   "serves or new ones? That gives four directions. The matrix says where to grow, not how."),
                ("Market penetration", "Penetration sells more of the same products in the same market, by winning non-buyers, taking customers from rivals or "
                                       "raising purchases per customer. It is the least risky cell, but in a mature market each extra point of share is taken "
                                       "from a rival who fights back."),
                ("Product development", "Product development offers new or improved products to current customers. It reuses brand, channel and customer "
                                        "knowledge, so the risk is in the product: a new technology to master, and cannibalisation of the old one."),
                ("Market development", "Market development takes today's products to new segments, uses, channels or countries. The product is proven, so the "
                                       "risk is in the market. A new country with the same product is market development, not diversification; going abroad "
                                       "adds the CAGE distance."),
                ("Diversification", "Diversification offers new products to new markets, so the firm has the least to reuse. It is the riskiest cell and "
                                    "the one most often entered by acquisition. It creates value only if the new business shares resources with the old "
                                    "ones (related), not just a corporate office (unrelated)."),
                ("The growth gap", "The growth gap is target − today − what each expansion cell adds. Size each option, count the cheaper, safer ones "
                                   "first; the rest must come from diversification, an acquisition or a lower target. Judge the option that fills it on "
                                   "its return, not the revenue it adds."),
            ],
            how=["Place every option in a cell, size it with the exhibit data and add up from today. Recommend the lowest-risk cells "
                 "first, show the remaining gap and say how to do the riskiest move (build, ally or buy)."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Disney began in 1923 as an animation studio; Mickey Mouse appeared in 1928 and Snow White, its first feature film, in "
                "1937. It opened Disneyland in 1955 and Walt Disney World in 1971, and has grown in every direction of Ansoff's matrix: "
                "more spending per guest, new films and streaming for the same families, the park formula abroad, cruises and "
                "television. When its own moves were not enough, it bought Pixar, Marvel, Lucasfilm and, in 2019, most of 21st Century "
                "Fox. The growth index in the gap slide is illustrative."]),
            figs=[
                dict(case=True, t="The four cells: Disney has grown in every one since 1971", fig=B.ex_ansoff_timeline("en"),
                     cap="Disney's moves on a timeline, one lane per cell of Ansoff's matrix, with their dates.",
                     side=["Each move keeps one thing Disney already had: the same parks and guests, the same families, the same park formula, or "
                           "the characters behind a new business."]),
                dict(case=True, t="Cell 1 to cell 4: the further from its parks, the more Disney had to learn", fig=B.ex_ansoff_risk("en"),
                     cap="What each move reused, what Disney had to learn and the risk that came with it.",
                     side=["The green part shrinks and the orange part grows from left to right: the risk follows the share of new capabilities, "
                           "not the size of the move."]),
                dict(case=True, t="The growth gap: Disney bought most of 21st Century Fox to close it",
                     fig=B.ex_ansoff_gap("en"),
                     cap="How far Disney's own cells take it against the target (illustrative index, today = 100), and the real deal that closed the gap.",
                     side=["The index is illustrative; the logic is the course's: count the cheaper cells first, then judge the gap-filler on its "
                           "return, not its revenue."]),
            ],
            trap="Ansoff says <b>where</b> to grow, not <b>how</b>: the same market development can be organic, an alliance or an acquisition. And a "
                 "new country with the same product is market development, not diversification.",
            sm=["Penetration → product or market development → diversification: risk and new capabilities rise from cell 1 to cell 4.",
                "Growth gap = target − today − what each cell adds. Disney filled every cell, then bought Fox for the rest."],
            rule="Classify each growth option in Ansoff, size it, and start with the lowest-risk cells.",
        )],
    ),
    dict(
        title="Make or buy: vertical integration and transaction costs",
        lead="A firm brings an activity in-house when using the market costs more than managing it inside.",
        mini=mini_integration(),
        gl="Backward to suppliers, forward to customers; integrate when transaction costs exceed administration costs.",
        steps=[dict(
            id="u7-integration",
            title="Transaction costs against administration costs",
            kp="Vertical integration decides where the firm's boundary lies along the value system: it brings in "
               "activities of its suppliers (<b>backward</b>) or of its customers (<b>forward</b>). Using the market "
               "has <b>transaction costs</b> (Ct: search, negotiation, contracts, monitoring, enforcement); doing it inside has <b>administration "
               "costs</b> (Cadm). If Ct &lt; Cadm, buy from the market; if Ct &gt; Cadm, integrate.",
            fig=B.fig_integ_frame("en"),
            ft="The framework: the firm's boundary, and Ct against Cadm",
            side=["Left, the two directions along the value system; right, one input bought or made: each bar stacks the price or own cost with its "
                  "hidden cost, and the lower bar wins."],
            cap="Vertical integration and the make-or-buy rule, drawn without figures: the case below shows which way a real firm moved and why.",
            pts=[
                ("Backward and forward", "Every product passes through a value system: suppliers, the firm, distributors and customers. Backward integration "
                                         "brings a supplier's activity inside; forward integration takes over distribution or sale. The question: is the "
                                         "activity worth more run by the firm than bought from the market?"),
                ("Transaction costs", "Buying from the market costs more than the price: finding suppliers, negotiating, monitoring and enforcing contracts. "
                                      "Transaction costs rise with asset specificity (investments that only serve this deal and expose one side to hold-up), "
                                      "uncertainty and frequency."),
                ("Administration costs", "Doing it inside also costs: coordination and overheads, capital tied up in assets that may sit idle, and weaker "
                                         "incentives. A specialist supplier with scale often makes the input more cheaply."),
                ("The decision rule", "Compare the full costs: market price plus transaction costs against own cost plus administration costs. Buy when Ct "
                                      "&lt; Cadm and make when Ct &gt; Cadm. A standard input with many suppliers is bought; a specific input with few "
                                      "suppliers is made, because Ct jumps."),
                ("Strategic side and in-between options", "Costs are not the whole answer: integration can protect a source of advantage, such as a scarce input or the customer "
                                                          "relationship, or just tie up capital. Between market and hierarchy sit long-term contracts, licences and minority "
                                                          "stakes."),
            ],
            how=["List the transaction costs with case evidence (few suppliers, specific assets, disputes, late deliveries), estimate "
                 "both full costs with the exhibit numbers and decide. Then ask whether owning the activity protects the advantage or "
                 "only ties up capital."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Disney's films need a steady flow of characters and stories, and it has drawn its boundary differently at each link. "
                "From 1991 Pixar made films that Disney financed and distributed under contract; when talks to renew it broke down in "
                "2004, Disney bought Pixar in 2006 for about $7.4bn in shares, then Marvel (2009) and Lucasfilm (2012). Toys go the "
                "other way: Disney licenses its characters to Hasbro and Mattel for a royalty. Forward, in 2017 it announced its films "
                "would leave Netflix, took control of the streaming firm BAMTech and launched Disney+ in 2019."]),
            figs=[
                dict(t="The calculation: make or buy 50,000 hinges", fig=B.calc_hinges("en"),
                     cap="Worked example 1 of this unit: the full cost of buying against the full cost of making, and the volume at which they are equal.",
                     side=["Each full cost is the price or own cost plus its hidden cost; the two lines cross near 27,800 hinges, the break-even point."]),
                dict(case=True, t="Backward and forward: Disney bought its studios and its way to viewers",
                     fig=B.ex_integ_chain("en"),
                     cap="Disney's value system: what it owns, what it licenses and what it leaves to the market.",
                     side=["Disney owns the links where its characters are made and shown, and licenses the ones others run more cheaply, such as "
                           "toy factories."]),
                dict(case=True, t="Transaction costs: high for Pixar's films, low for toy making", fig=B.ex_integ_drivers("en"),
                     cap="The three drivers of transaction costs, and administration cost, for Pixar's films and for toy making.",
                     side=["High specificity, uncertainty and frequency made the Pixar contract costly to run, so Disney bought; toys are standard "
                           "work for many makers, so it licenses."]),
                dict(case=True, t="Forward: Disney took its new films from Netflix to Disney+ (2019)",
                     fig=B.ex_integ_forward("en"),
                     cap="Licensing new films to a streamer against running its own service: what each side gives and costs.",
                     side=["The licence brought cash without investment, but the viewer and the data stayed with Netflix; Disney judged that "
                           "hidden cost higher than running its own service."]),
            ],
            trap="Do not compare only the price: the supplier can be cheaper than your own cost (it has scale) and integrating can still win if "
                 "transaction costs are high. And integration is not all or nothing: long-term contracts, licences and minority stakes sit in between.",
            sm=["Backward (supplier) or forward (customer). Integrate when Ct (search, negotiation, contracts, monitoring, specific investments) "
                "exceeds Cadm.",
                "Disney bought Pixar, Marvel and Lucasfilm (backward), launched Disney+ (forward) and licenses its toys (market)."],
            rule="Buy when Ct < Cadm, make when Ct > Cadm; asset specificity is what drives Ct up.".replace("<", "&lt;").replace(">", "&gt;"),
        )],
    ),
    dict(
        title="Related or unrelated diversification, and what the parent adds",
        lead="Diversification only creates value if the businesses are worth more together than apart: through shared resources or through a parent that manages them better.",
        mini=mini_divers(),
        gl="Related: horizontal links (scope, market power). Unrelated: vertical links (parenting, restructuring, portfolio).",
        steps=[dict(
            id="u7-diversification",
            title="Horizontal synergies against a value-adding parent",
            kp="Diversification adds businesses with new products in new markets, and it only creates value if the businesses "
               "are worth more together than apart. In <b>related</b> diversification the value comes from horizontal links, resources and "
               "activities shared between the businesses; in <b>unrelated</b> diversification there are none, so the value must come from the "
               "<b>corporate parent</b> through better central functions, restructuring or the allocation of cash.",
            fig=B.fig_div_frame("en"),
            ft="The framework: horizontal links or a value-adding parent",
            side=["Left, the links run sideways between businesses that share one resource; right, they only run down from the corporate office. "
                  "The bottom box is the test both must pass."],
            cap="Related and unrelated diversification and the test they share, drawn without figures: the case below shows a group built on one resource.",
            pts=[
                ("The test: 1 + 1 &gt; 2", "A diversified group makes sense only if each business is worth more inside it than alone, and Porter sets three tests: "
                                           "the new industry is attractive (five forces); the cost of entry does not swallow the future profit; and the business "
                                           "is better off inside the group, through a synergy with a name and a number."),
                ("Related diversification", "Related businesses share a brand, technology, channel or competence. Sharing gives economies of scope and market "
                                            "power: joint bargaining, cross-subsidies, vertical integration. The risk is overestimating the link: shared customers "
                                            "or a shared name are not synergy unless they change cost or revenue."),
                ("Unrelated diversification", "Without shared operations the corporate office must add the value itself, as a parent (central functions, know-how), a "
                                              "restructurer (buys and fixes businesses) or a portfolio manager (moves cash between them). If it does none better than "
                                              "the capital market, the group is worth less than its parts: conglomerates often trade at a discount."),
                ("Portfolio management", "The portfolio role uses the BCG matrix: cash cows fund the stars and the question marks worth backing, and the dogs "
                                         "are fixed or sold. The parent adds value only if it allocates cash better than investors buying the shares themselves."),
                ("Managerial motives", "Diversification is sometimes chosen for the managers, not the shareholders: growth for its own sake, prestige, higher "
                                       "pay, or spreading a risk investors can spread more cheaply. These motives fail the better-off test and are common "
                                       "reasons it destroys value."),
            ],
            how=["Classify the new business (related through which resource, or unrelated), name the synergy and put a number on it, and "
                 "run the three tests: attractive industry, entry cost below value created, better off inside the group."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Disney's businesses are linked by one resource: its characters and stories, from Mickey Mouse and the princesses to "
                "Pixar, Marvel and Star Wars. A film creates the character; parks, cruises, toys, games, stage shows, television and "
                "Disney+ then earn from it for years. Frozen (2013) followed that path, and Marvel, bought in 2009 for about $4bn in "
                "cash and shares, was bought to feed it. The centre also moves cash from the parks and television channels to fund the "
                "losses of streaming."]),
            figs=[
                dict(case=True, t="Related diversification: one Frozen film fed six Disney businesses",
                     fig=B.ex_div_related("en"),
                     cap="Frozen's path through Disney's businesses from 2013 to 2020, one lane per business.",
                     side=["Each business reuses a character the films have already paid for, which is economies of scope; Disney's size in "
                           "licensing and parks adds market power."]),
                dict(case=True, t="The test: Marvel passed attractiveness and better-off; watch the price",
                     fig=B.ex_div_tests("en"),
                     cap="Porter's three tests applied to Disney's purchase of Marvel, with the evidence for the better-off test.",
                     side=["The better-off test is proven by what came later: Marvel's characters earned more inside Disney, in films, parks and "
                           "Disney+, than Marvel could earn alone."]),
                dict(case=True, t="Portfolio management: Disney's parks and TV paid for streaming's losses",
                     fig=B.ex_div_portfolio("en"),
                     cap="Disney's main businesses on the BCG matrix (positions read from the case, not market data) and the cash the centre moved.",
                     side=["The parks are the cash cow and Disney+ the question mark; the centre adds value only if it funds the streaming bet "
                           "better than investors would."]),
            ],
            trap="Shared customers or a shared name are not synergy unless they change cost or revenue. And diversifying because the group has "
                 "spare cash, or for prestige, fails the better-off test.",
            sm=["Related: shared resources and activities (scope, market power). Unrelated: a parent that adds value (parenting, restructuring, "
                "portfolio).",
                "Three tests: attractive industry, cost of entry, better-off. Disney: one pool of characters across every business."],
            rule="Diversify only where you can name the shared resource, or the parent's skill, and put a number on it.",
        )],
    ),
    dict(
        title="Build, ally or buy: internal growth, alliances and M&A",
        lead="Once the direction is clear, choose the method: build it yourself, cooperate with a partner or buy a company that already works.",
        mini=mini_modes(),
        gl="Build: control but slow. Ally: shared, faster, reversible. Buy: fast and full control, but a premium and integration risk.",
        steps=[dict(
            id="u7-modes",
            title="Choosing the method of growth, and the seven types of alliance",
            kp="Once the direction is clear, the firm chooses the method of growth: <b>internal development</b> (building "
               "with its own resources), an <b>alliance</b> (cooperating with partners that keep their legal identity) or a "
               "<b>merger or acquisition</b>. No method is best in general: each wins on some of five criteria, speed, "
               "control, cost and capital, integration risk and reversibility, and the case decides which of them matter.",
            fig=B.fig_modes_frame("en"),
            ft="The framework: build, ally or buy on five criteria",
            side=["Read across a row to compare the methods on one criterion: green is a strength, red a weakness. Speed against control and "
                  "reversibility is the usual trade-off."],
            cap="The three methods of growth on the five criteria, drawn without companies: the case below shows which criterion decided each real choice.",
            pts=[
                ("Build: internal development", "Building keeps full control, avoids sharing profits or blending cultures, and spreads the investment over time with no "
                                                "premium. Its price is time: new capabilities take years, and rivals take the best customers first. It fits when the "
                                                "capability is close to what the firm already does."),
                ("Ally: alliances", "An alliance pools resources while each partner keeps its identity. It gives access to markets, money, know-how or "
                                    "technology with less capital, and can be undone. It fails through conflicts over control, shared-away profits and "
                                    "know-how leaking to a rival. Seven types, looser to tighter: long-term contract, franchise, licence, subcontracting, "
                                    "spin-off, consortium and joint venture (the Spanish UTE is a temporary one)."),
                ("Buy: mergers and acquisitions", "Buying is the fastest method and gives full control above half of the shares. Its costs come on day one: a premium, "
                                                  "often above 30%, and an integration risk behind most failed deals. It fits when speed matters and the target holds "
                                                  "something unique, provided the price stays below the value it adds."),
                ("The five criteria", "The criteria (speed, control, cost and capital, integration risk, reversibility) rarely point the same way: buying is "
                                      "fast but costly and hard to undo, building is controlled but slow, allying sits in between. Put numbers on the options "
                                      "with NPV when the case allows."),
            ],
            how=["Name the options, rate them on the five criteria with case evidence, value them when the exhibits allow, and recommend "
                 "one with the criterion that decided it. If it is an alliance, name the type."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Disney has used every method of growth. It built its American parks itself, Disneyland in 1955 and Walt Disney World "
                "in 1971, and created Disney+ in-house on streaming technology it had bought. Abroad each park differs: Tokyo "
                "Disneyland (1983) is owned and run by a Japanese company under licence, Disneyland Paris (1992) began as a listed "
                "company whose outside shareholders Disney bought out in 2017, and Hong Kong (2005) and Shanghai (2016) are joint "
                "ventures with the Hong Kong government and a Shanghai state-owned group. For characters it bought Pixar, Marvel, "
                "Lucasfilm and most of 21st Century Fox."]),
            figs=[
                dict(t="The calculation: build, ally or buy for PagoYa", fig=B.calc_pagoya("en"),
                     cap="Worked example 3 of this unit: the three methods valued with NPV, profits as perpetuities at 10%.",
                     side=["A perpetuity is worth profit / rate one year before the first payment; discount it to today and subtract what you pay."]),
                dict(case=True, t="Build, ally or buy: each Disney choice won one criterion, gave up another",
                     fig=B.ex_modes_tradeoff("en"),
                     cap="Three real Disney choices, each between the criterion it gave up and the one that decided it.",
                     side=["Each choice gave something up: the Florida park took years, Shanghai shares control with a state partner, Marvel cost a "
                           "premium; each won on what mattered."]),
                dict(case=True, t="Ally: abroad, Disney chose a different formula for every park", fig=B.ex_modes_parks("en"),
                     cap="Disney's parks on a timeline, coloured by the method of entry.",
                     side=["The Ansoff cell is the same each time; what changes is who invests, who controls and who takes the profit, from a "
                           "licence with no Disney capital to full ownership."]),
                dict(case=True, t="Seven types of alliance: Disney licenses small bets and shares large ones",
                     fig=B.ex_modes_alliances("en"),
                     cap="The seven alliance types of the course, from looser to tighter, with Disney's use of each.",
                     side=["Disney uses both ends of the ladder: licences and contracts when a partner can do the work, joint ventures when a "
                           "market needs a large shared investment."]),
            ],
            trap="A joint venture is a new company owned by the partners; a consortium or a long-term contract is not. In a franchise the "
                 "franchisee runs the whole business under your format; in a licence it only pays to use one asset.",
            sm=["Build = control, slow; ally = shared, faster, reversible; buy = fast, full control, premium and integration risk.",
                "Seven alliance types: contract, franchise, licence, subcontracting, spin-off, consortium, JV/UTE. Disney parks: built, licensed, JVs."],
            rule="Choose the method by speed, control, cost and reversibility, and name the alliance type precisely.",
        )],
    ),
    dict(
        title="Mergers and acquisitions: synergies, premium, risks and defences",
        lead="An acquisition creates value only if the synergies, net of integration costs, are worth more than the premium paid.",
        mini=mini_ma(),
        gl="Value to the buyer = standalone + synergies − integration costs; pay more than that and value is destroyed.",
        steps=[dict(
            id="u7-ma",
            title="Will the deal create value? The synergy bridge",
            kp="In a <b>merger</b> two firms combine into one legal entity; in an <b>acquisition</b> one buys the shares "
               "of another and both may survive. Buyers usually pay a <b>premium</b> above the market value, often more than 30%, and the "
               "course cites that 70–90% of acquisitions destroy value for the buyer's shareholders. A deal only creates value if the "
               "<b>synergies</b>, net of integration costs, are worth more than the premium.",
            fig=B.fig_ma_frame("en"),
            ft="The framework: the synergy bridge and control by stake",
            side=["The bars climb from the target's standalone value to its value for this buyer; if the price bar is taller, the premium has "
                  "handed the synergies to the seller."],
            cap="The synergy bridge, the rules that go with it and the control each stake gives, drawn without figures: the case below fills them with real deals.",
            pts=[
                ("Merger or acquisition", "In a merger one legal entity is left: two firms create a new one (natural merger), one absorbs the other (absorption), "
                                          "or a split-off unit is merged into another (spin-off). In an acquisition the buyer takes a stake and the target can "
                                          "remain a subsidiary. Payment is cash, debt or shares; for a listed target, a takeover bid."),
                ("Standalone value", "The bridge starts from the target's standalone value, from its market, competitors, share and results, valued with "
                                     "discounted cash flows; for a listed target the share price is the first reference. Whatever the target could achieve "
                                     "without this buyer belongs here, not among the synergies, or the buyer pays twice."),
                ("Synergies and integration costs", "Synergies are the extra value created only by combining the firms. Cost synergies (scale in staff, buildings, "
                                                    "distribution, production, R&amp;D) are the most reliable; revenue synergies (cross-selling, channels, technology, "
                                                    "talent) the hardest. Value them as present values (a perpetuity of S a year is worth S / r) and subtract integration "
                                                    "costs."),
                ("Premium and the value rule", "The premium is the price above the standalone value, and it goes to the target's shareholders on day one. The buyer "
                                               "gains only if net synergies exceed it, so the maximum premium is net synergies / standalone value. A bidding war "
                                               "raises the premium, not the synergies: the winner often overestimated them."),
                ("Risks", "The checklist sets the risks against the synergies. Financial: the price, its funding and wrong estimates; legal: "
                          "competition authorities and permits; rivals may outbid or copy the synergies; integration: operations, culture and "
                          "technology, where clashes lose the people the buyer paid for."),
                ("Control by stake and defences", "Control depends on the stake: below 50% a minority with influence but no command, 50% to 80% majority control that "
                                                  "consolidates the target, above 80% absolute control. Defences against a hostile bid include greenmail (buying back the "
                                                  "raider's shares at a premium), golden parachutes (large payouts to dismissed executives) and poison pills (cheap new "
                                                  "shares for existing holders)."),
            ],
            how=["Value the target alone, add each synergy at present value, subtract integration costs and compare with the price: does "
                 "it create value, what is the maximum premium, which checklist risks could stop it? Then state the control the stake "
                 "gives."],
            case=dict(name="The Walt Disney Company", ctx=[
                "Disney is one of the most active buyers in its industry. It bought Pixar in 2006 for about $7.4bn in shares, Marvel in "
                "2009 and Lucasfilm in 2012 for about $4bn each. Its largest deal was 21st Century Fox: Disney agreed in December 2017 "
                "to buy most of its film, television and international assets, Comcast made a higher cash offer in June 2018, Disney "
                "raised its bid to $71.3bn in cash and shares, and Comcast withdrew; the deal closed in March 2019, with a majority of "
                "Hulu, which Disney later took to 100%. Prices are as reported."]),
            figs=[
                dict(case=True, t="Synergies: Disney paid for Pixar in 2006; the synergies came for years",
                     fig=B.ex_ma_pixar("en"),
                     cap="The price Disney paid for Pixar in 2006 and the synergies that followed it, on a timeline.",
                     side=["The deal is cited as a success because what Disney drew from it in parks, products and Pixar's leaders at Disney "
                           "Animation was worth more than the premium it paid."]),
                dict(case=True, t="Premium: the bidding war with Comcast lifted Fox from $52bn to $71bn", fig=B.ex_ma_fox_price("en"),
                     cap="The three bids for 21st Century Fox (2017–2018) and what the extra price meant for the value rule.",
                     side=["The bidding war added about $19bn to the price and no synergy: at an illustrative 10%, that alone matched the cost "
                           "synergies Disney announced."]),
                dict(case=True, t="Risks: the Fox deal hit the legal, financial and competitor boxes", fig=B.ex_ma_fox_risks("en"),
                     cap="The M&amp;A checklist filled with the Fox deal: the synergies Disney expected and the risks that came with them.",
                     side=["Regulators made Disney sell Fox's 22 regional sports networks, and Comcast's rival bid set the price: two risks that "
                           "cost money before any synergy arrived."]),
                dict(case=True, t="Control by stake: Disney's Hulu stake rose from 30% to 100% (2009–2023)", fig=B.ex_ma_hulu("en"),
                     cap="Disney's stake in Hulu over time, against the 50% and 80% control thresholds.",
                     side=["As a minority owner Disney had to agree with rival studios; with the majority in 2019 it ran Hulu, and at 100% it "
                           "could fold Hulu into Disney+ on its own."]),
            ],
            trap="Do not count synergies the buyer could get without buying, or that rivals can copy. The premium is paid on day one while "
                 "synergies arrive later and are uncertain: discount them and subtract the integration costs.",
            sm=["Value to the buyer = standalone + PV(synergies) − integration costs; premium below net synergies. Control: &lt;50% minority, "
                "50–80% majority, &gt;80% absolute.",
                "Disney: Pixar's synergies beat its premium; the bidding war for Fox raised the price by about $19bn."],
            rule="Pay a premium below the net synergies, or walk away.",
        )],
    ),
    dict(
        title="Restructuring and exit: what the company stops doing",
        lead="When a business destroys value, the parent first tries to fix it (assets, capital, management) and otherwise exits by selling, harvesting or liquidating.",
        mini=mini_restr(),
        gl="Fix it (assets, capital, management) or exit it: sale, harvest or liquidation, whichever is worth the most.",
        steps=[dict(
            id="u7-restructuring",
            title="Fix it or leave it",
            kp="Restructuring is the opposite of growth: the firm redefines its scope when a business destroys value. It first "
               "diagnoses why, then tries to fix the business inside by restructuring its <b>assets</b>, its <b>capital</b> or its "
               "<b>management</b>; if that is not enough, it exits by <b>sale</b>, <b>harvest</b> or <b>liquidation</b>, whichever "
               "is worth the most.",
            fig=B.fig_restr_frame("en"),
            ft="The framework: diagnose, fix inside, or exit at the highest value",
            side=["Read left to right: the cause decides whether the business can be fixed inside, and only when it cannot are the three exits "
                  "compared, by the value each brings."],
            cap="From the diagnosis to the decision, drawn without figures: the case below shows each remedy and each exit in one group.",
            pts=[
                ("Diagnose the cause", "The triggers are losses or a business with no synergies with the group, but the remedy depends on the cause: "
                                       "inefficient management, growth beyond capacity, the wrong competitive strategy, high costs, new rivals and a "
                                       "structural fall in demand. The first four are usually fixed inside; the last two often call for an exit."),
                ("Restructure assets and capital", "Asset restructuring sells or closes unproductive assets and cuts costs. Capital restructuring changes the debt and "
                                                   "equity mix: more equity when debt is too heavy, more debt when a solid business can carry it. Both repair the numbers, "
                                                   "not the cause."),
                ("Restructure management", "Management restructuring changes the top team, structure and reporting lines. It is the remedy for inefficient "
                                           "management or a structure that no longer fits the strategy (structure follows strategy). It is the hardest to carry "
                                           "out, because it moves power and jobs."),
                ("Exit: sale, harvest or liquidation", "A sale passes the business to someone who values it more: another company, the public through an offering or its "
                                                       "managers in a buyout. Harvest stops investing, prices for cash and lets the business shrink before closing it. "
                                                       "Liquidation sells the assets one by one. Harvest rescues nothing and can speed the decline."),
                ("Pick the highest value", "Compare the exits as values at the same date: sale price today, present value of the harvest cash, and what the assets "
                                           "fetch. Choose the highest, but test the estimates when two are close, since a buyer's offer is certain and harvest "
                                           "cash is not, and check what the unit gives the rest of the group."),
            ],
            how=["Name the cause of the losses with case evidence, say whether it can be fixed inside and with which restructuring, and "
                 "if not, value the three exits and recommend the highest. Add the people side: an early announcement protects the price "
                 "but needs a plan for staff and customers."],
            case=dict(name="The Walt Disney Company", ctx=[
                "After 2019 Disney faced several problems at once: streaming lost money every year while Disney+ grew, cord-cutting "
                "shrank the audience of its TV channels, and a 2020 reorganisation had moved budget decisions away from the people who "
                "made the content. Bob Iger returned as chief executive in November 2022 and in 2023 reorganised the group into three "
                "segments, cut about 7,000 jobs and set a target of $5.5bn of cost savings; streaming made its first profit in 2024. "
                "Disney also left businesses: it sold Miramax in 2010, sold Fox's regional sports networks in 2019 as regulators "
                "required, closed Blue Sky in 2021 and in 2024 merged its Indian business into a joint venture led by Reliance."]),
            figs=[
                dict(t="The calculation: sell, harvest or liquidate a division", fig=B.calc_harvest("en"),
                     cap="Worked example 6 of this unit: discount the harvest cash year by year and compare it with the offer and the asset value.",
                     side=["Each year's cash is divided by 1.1 to the power of its year: 7.27 + 4.96 + 4.51 = 16.7, just below the €18m offer, so "
                           "selling wins by a small margin."]),
                dict(case=True, t="Diagnose the cause: each Disney problem after 2020 had its own remedy", fig=B.ex_restr_diag("en"),
                     cap="Five causes from the course's list, the evidence in Disney's case and the remedy it chose.",
                     side=["Overstretched growth, management and costs were fixed inside; the structural fall in TV demand and the lost Indian "
                           "rights led to harvest and a partial exit."]),
                dict(case=True, t="Restructure management: in 2023 Disney gave budgets back to creators",
                     fig=B.ex_restr_mgmt("en"),
                     cap="Disney's structure before and after the 2023 reorganisation.",
                     side=["In 2020 a separate distribution unit decided where content went and with what budget; from 2023 each segment's "
                           "leaders controlled both again."]),
                dict(case=True, t="Exit: Disney used all three, a sale, a harvest and a closure",
                     fig=B.ex_restr_exits("en"),
                     cap="Disney's exits sorted by the course's three types; reading the TV channels as a harvest is an interpretation of the case.",
                     side=["Each exit follows the value rule: a sale where a buyer valued the unit more than Disney did, a closure where neither a "
                           "buyer nor cash was left."]),
            ],
            trap="Harvest does not rescue a business: it lets it shrink while taking the cash. And the loss-making unit is not always the one to "
                 "drop: check first what it gives the rest of the group.",
            sm=["Fix inside: assets, capital or management. Exit: sale, harvest or liquidation, whichever is worth the most.",
                "Disney 2023: three segments, about 7,000 jobs and $5.5bn of savings; it sold Miramax and Fox's sports networks and closed Blue Sky."],
            rule="Diagnose the cause, fix what can be fixed, and exit at the highest value when it cannot.",
        )],
    ),
]

EXS = [
    ("A furniture maker buys 50,000 hinges a year at €2.00 each. Searching for, negotiating with and monitoring the supplier costs €30,000 a year, "
     "and late deliveries cost another €20,000 in stopped production. Making the hinges needs machines with €60,000 of annual depreciation, "
     "€1.10 of materials and labour per hinge and €15,000 of coordination overheads. Make or buy? What if volume falls to 30,000?",
     "<p><b>Buy</b>: 50,000 × 2.00 = €100,000 + transaction costs 30,000 + 20,000 = <b>€150,000</b> (€3.00 per hinge).</p>"
     "<p><b>Make</b>: 60,000 + 50,000 × 1.10 + 15,000 = <b>€130,000</b> (€2.60 per hinge). Transaction costs (€50,000) exceed administration "
     "costs (€15,000) by more than own production costs exceed the market price (115,000 − 100,000 = €15,000): make, saving €20,000 (13%).</p>"
     "<p>At 30,000 hinges: buy = 60,000 + 50,000 = €110,000; make = 60,000 + 33,000 + 15,000 = €108,000. Almost equal: the machines are a fixed "
     "cost, so integration only pays with enough volume. Check first whether a better contract (penalties for late delivery) would cut the transaction costs.</p>"),
    ("ParqueSol, a fictional chain of children's parks with €80m of revenue, wants €120m in four years. Options: (a) annual passes and more spending "
     "per visit in its three parks, +€10m; (b) indoor play centres for the same families in the same cities, +€8m; (c) a park in Portugal, +€12m; "
     "(d) buying a chain of bowling alleys in other cities, +€15m of revenue at a 20% margin, for €90m. Classify the options and close the gap.",
     "<p>(a) <b>Market penetration</b>; (b) <b>product development</b> (new product, same customers); (c) <b>market development</b> (same product, new "
     "country); (d) <b>diversification</b> by acquisition (new product, new customers).</p>"
     "<p>80 + 10 + 8 + 12 = €110m: a gap of €10m. Option (d) closes it (€125m) but brings 15 × 20% = €3m of profit a year for €90m, a 3.3% return: "
     "poor, and the riskiest cell.</p><p><b>Recommendation</b>: do (a), (b) and (c) in that order, and either lower the target to about €110m or look "
     "for a related diversification that uses the characters (for example, licensing) instead of the bowling alleys.</p>"),
    ("PagoYa, a fictional Spanish fintech, wants to enter Mexico. Build: €25m today, profit €8m a year from year 4. Joint venture 50/50 with a "
     "Mexican bank: €10m today, profit €12m a year from year 2, half for PagoYa. Buy a local fintech: €70m today, profit €10m a year from year 1 "
     "(including synergies). Discount rate 10%, profits as perpetuities. Which method?",
     "<p><b>Build</b>: (8 / 0.10) / 1.1³ = 80 / 1.331 = 60.1 → NPV 60.1 − 25 = <b>€35.1m</b>.</p>"
     "<p><b>Joint venture</b>: (6 / 0.10) / 1.1 = 54.5 → NPV 54.5 − 10 = <b>€44.5m</b>.</p>"
     "<p><b>Buy</b>: 10 / 0.10 = 100 → NPV 100 − 70 = <b>€30.0m</b>.</p>"
     "<p>The joint venture creates the most value, is fast and reversible, and the bank brings licences and customers. Its risks are shared control "
     "and partner conflicts: agree an option to buy the partner's half later. Buying is fastest but the price leaves the least value.</p>"),
    ("BuyCo offers €26 a share for TargetCo, which trades at €20 with 50m shares. Expected synergies: €12m a year of cost savings and €4m a year of "
     "extra profit from revenue, as perpetuities at 10%; integration costs €30m. (a) Does the deal create value for BuyCo? (b) What is the "
     "maximum price per share? (c) What does BuyCo control with 60% of the shares?",
     "<p>(a) Standalone value = 20 × 50m = €1,000m. Premium = 6 / 20 = 30%, €300m. Net synergies = 12 / 0.10 + 4 / 0.10 − 30 = 120 + 40 − 30 = "
     "<b>€130m</b>. 130 − 300 = <b>−€170m</b>: it destroys value.</p>"
     "<p>(b) Maximum premium = 130 / 1,000 = 13%: <b>€22.60</b> a share.</p>"
     "<p>(c) 60% is <b>majority control</b> (50–80%): it controls the board and consolidates TargetCo, but minority shareholders remain; above 80% "
     "it would have absolute control.</p>"),
    ("Classify each cooperation: (a) Nestlé selling Starbucks coffee and capsules in supermarkets since 2018; (b) local owners running McDonald's "
     "restaurants; (c) Airbus in 1970; (d) Inditex and Trent (Tata group) selling Zara in India; (e) Foxconn assembling iPhones; (f) three "
     "construction firms building one stretch of motorway together.",
     "<p>(a) <b>Licence</b>: the right to use a brand. (b) <b>Franchise</b> (service franchise: brand, format and know-how). (c) <b>Consortium</b>: "
     "several firms doing what none could alone. (d) <b>Joint venture</b>: a company owned by both partners. (e) <b>Subcontracting</b>: Apple keeps "
     "responsibility for the product. (f) <b>UTE</b>: a temporary joint venture for one project.</p>"),
    ("A group's division has no operating profit left and needs €5m a year of investment to stay competitive. A rival offers €18m for it. If the "
     "group stops investing, the division yields €8m, €6m and €4m over three years and then closes, selling its assets for €2m. Selling the "
     "assets today would bring €12m. Discount rate 10%. What should the group do?",
     "<p><b>Sale</b>: <b>€18m</b> today.</p>"
     "<p><b>Harvest</b>: 8 / 1.1 + 6 / 1.1² + (4 + 2) / 1.1³ = 7.27 + 4.96 + 4.51 = <b>€16.7m</b>.</p>"
     "<p><b>Liquidation</b>: <b>€12m</b>.</p>"
     "<p>Sell: 18 &gt; 16.7 &gt; 12. Before deciding, check the cause (if it were bad management, a management restructuring could be worth more "
     "than any exit) and whether the division gives the rest of the group synergies that would be lost.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u7-ansoff': "Ansoff's matrix crosses existing or new products with existing or new markets: penetration, product development, market development and diversification. Risk rises as the firm moves away from the first cell, and the growth gap shows how far the safer cells go.",
    'u7-integration': "Vertical integration sets the firm's boundary along the value system, backward into suppliers or forward into customers. If transaction costs (Ct) are below administration costs (Cadm), buy from the market; if above, integrate.",
    'u7-diversification': "Diversification adds new products in new markets and creates value only if the businesses are worth more together. Related: horizontal links share resources and activities. Unrelated: value comes from the parent's central functions, restructuring or cash allocation.",
    'u7-modes': 'After the direction, choose the method: internal development, alliance (partners keep their identity) or merger or acquisition. Compare them on speed, control, cost and capital, integration risk and reversibility.',
    'u7-ma': "A merger forms one legal entity; an acquisition buys another's shares. Buyers often pay premiums above 30% and the course cites 70 to 90% of deals destroying value, so a deal pays only if net synergies exceed the premium.",
    'u7-restructuring': 'Restructuring redefines scope when a business destroys value: diagnose the cause, fix it by restructuring assets, capital or management, and if that fails exit by sale, harvest or liquidation, whichever is worth most.',
}
