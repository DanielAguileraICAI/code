"""qz-n03 Grupo Cendal: a family fashion group deciding what to keep and what to sell.

A new case written for this page in the format of the course case (Termoibérica); the eight questions follow last year's
final exam (Veritas), each worth 1.25 points. All companies, people and figures are fictional.
"""
from working import WORK, STEP


# ------------------------------------------------------------------ html helpers
def T(rows, head, num=()):
    return ('<div class="tbl"><table><thead><tr>' +
            "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
            "</tr></thead><tbody>" +
            "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>"
                    for r in rows) +
            "</tbody></table></div>")


def P(s):
    return "<p>%s</p>" % s


def UL(items):
    return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"


def H(s):
    return "<h4>%s</h4>" % s


def RECO(s):
    return '<p class="reco">%s</p>' % s


# ================================================================== Grupo Cendal
CENDAL = dict(
    id="qz-n03", kind="new", order=3,
    title="Grupo Cendal: what to keep, what to sell",
    toc="Grupo Cendal",
    top=[4, 7, 3, 6, 8, 9],
    meta="Corporate strategy and portfolio, the whole course, 10 points, about 3 hours",
    card=dict(sector="Fashion and home textiles", type="Corporate strategy and portfolio",
              brief="A Sabadell family fashion group with five businesses is asked for €93m of investment, but a bond due in 2028 leaves about €55m, "
                    "and a fund wants to sell in 2029.",
              ask="Which businesses should Cendal grow, keep for cash, restructure or sell, and how should Brezo enter France?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="Grupo Cendal case, fictitious teaching case",
             title="Grupo Cendal: what to keep, what to sell", sub="Case on corporate strategy and portfolio management"),
    source="A new case written for this page in the format of the course case (fictitious company); the questions follow last year's final exam.",
    context=[
        "<h4>1. Grupo Cendal: from a Sabadell mill to five businesses</h4>",
        P("Grupo Cendal S.A. designs and sells clothing and home textiles through 360 stores in Spain and its own online shops. The company was "
          "founded in 1968 by Josep Roura as a wool weaving mill in Sabadell, the textile town north of Barcelona, and for twenty-five years it sold "
          "fabric to Catalan garment makers. When Asian imports emptied the mills in the early 1990s, his son Jordi Roura closed the looms and "
          "opened the first Cendal store in Sabadell in 1993, selling mid-priced women's fashion designed in-house. In 2026 the group sold €522 million, earned an operating profit (EBIT) of €40.7 million, a margin "
          "of 7.8%, and employed 4,100 people."),
        P("The heart of the group has always been Cendal Mujer, and its advantage has a name inside the company: “the five weeks”. A design "
          "studio of 60 people in Sabadell works with a network of 35 partner workshops in northern Portugal and around Tangier, most of them "
          "with Cendal for more than fifteen years. Because the workshops are close and know the house, a garment drawn on a Monday can be in "
          "the stores five weeks later, against about twenty weeks for rivals that buy finished garments in Asia. Cendal pays the workshops at "
          "30 days and gives them work in every month of the year. Every store is restocked twice a week from the logistics hub in Sabadell, "
          "and the purchases of the 3.1 million members of the Cendal Club reach the design team every Monday. The result is small first orders "
          "that are repeated only if they sell, and fewer markdowns: Mujer sells 78% of its garments at full price, against an average of about 60% in Spanish mid-priced fashion."),
        P("Over the last decade the family used the cash of Mujer to add businesses. In 2015 it bought Lino Casa, a home-textile chain, to "
          "diversify away from fashion. In 2019 it created Brezo, an outdoor and athleisure brand, and in 2024 it launched Cendal Re, a resale "
          "platform for used Cendal garments. Cendal Kids, the children's brand, dates from 1996. To fund that growth and to buy out two "
          "cousins, the family sold 30% of the group in 2021 to Lluerna Capital, a Barcelona private-equity fund. The shareholders' agreement "
          "gives Lluerna two of the seven seats on the board and the right to ask for the sale of its stake from 2029. The Roura family keeps "
          "the other 70%."),
        P("In January 2024 Jordi Roura moved to the chair and his daughter Clara Roura, an economist who had run Cendal Mujer for four years, "
          "became chief executive. She knows the core business better than anyone, and she knows that the group she now runs is no longer the "
          "one her father built."),
        "<h4>2. Five businesses, one network</h4>",
        P("Each business has its own managing director, its own accounts and, since 2022, its own investment budget."),
        P("<b>Cendal Mujer.</b> Mid-priced fashion for women aged 30 to 55, in 190 stores in Spanish city centres and shopping centres and online "
          "(18% of sales). With 14% of its segment it is the leader, ahead of a national chain with 10%; the large Spanish fashion groups and the "
          "international chains compete in the same streets, with younger customers and lower prices. Sales fell from €330 million in 2024 to "
          "€320 million in 2026, in a market that grows about 1% a year, but the EBIT margin held at 11%."),
        P("<b>Brezo.</b> Created in 2019 by Pau Gironella, a former Mujer product manager, Brezo sells outdoor and "
          "athleisure clothing to customers aged 25 to 45. It uses the same studio, the same workshops and the same "
          "club as Mujer, and sells 60% online and 40% through 40 stores. Its sales rose from €58 million in 2024 to €85 million in 2026 in a "
          "market growing 14% a year, and with 12% of the segment it is already slightly ahead of the specialist chain that comes second, with "
          "10%. The EBIT margin is 9%, held down by the marketing it needs to grow."),
        P("<b>Cendal Re.</b> Launched in 2024 by Laia Puig, Cendal Re takes back used Cendal "
          "garments in any Mujer store in exchange for a credit of €3 per garment, then cleans, grades and resells them online at an average of "
          "€8. In 2026 it resold 1.5 million garments and sold €12 million, but lost €2.2 million. The second-hand clothing market grows about 25% a "
          "year, driven by peer-to-peer resale apps, which hold about 18% of it against Cendal Re's 5%. What makes Cendal Re different is where "
          "its garments come from: 420,000 customers brought garments to a Mujer store in 2026, and 38% of them bought something new the same "
          "day, with an average ticket of €45."),
        P("<b>Lino Casa.</b> Bought in 2015 for €26 million, Lino Casa sells bedding, towels and curtains in 60 stores. It buys finished products "
          "from suppliers in Pakistan and India on six-month cycles, keeps its own loyalty card and shares with the rest of the group only the "
          "logistics hub. Its sales fell from €47 million to €45 million between 2024 and 2026 in a market growing 3% a year, where it holds 6% "
          "against 15% for the leader, a furniture and home chain. Its EBIT margin is 4%."),
        P("<b>Cendal Kids.</b> The oldest brand after Mujer and the family's favourite: Jordi Roura's mother drew its first collection. Kids "
          "sells clothing for children aged 0 to 12 in 70 stores and online. The market shrinks about 2% a year with the fall in births, and "
          "online pure players and the large fashion groups sell basics cheaper. Kids holds 4% of its market against 16% for the leader, its "
          "sales fell from €68 million to €60 million in two years, and it has lost money in both: an EBIT margin of −3% in 2026. It still "
          "accounts for about 15% of the orders the group places with the partner workshops."),
        T([
            ["Customer and offer", "Women 30 to 55, mid-priced fashion", "Ages 25 to 45, outdoor and athleisure", "Buyers of used Cendal garments",
             "Households, home textiles", "Parents of children 0 to 12"],
            ["Design and sourcing", "Sabadell studio, 35 near-shore workshops (5 weeks)", "Same studio and workshops",
             "Garments taken back in Mujer stores", "Asian suppliers, six-month cycles", "Same studio and workshops"],
            ["Channel", "190 stores, 18% online", "40 stores, 60% online", "100% online, take-back in Mujer stores", "60 stores, 8% online",
             "70 stores, 15% online"],
            ["Cendal Club", "Yes", "Yes", "Yes (credit for returns)", "No, own card", "Yes"],
            ["Main problem in 2026", "Flat market, low-price rivals", "Needs money to keep growing", "Loses money while it gains scale",
             "Falling sales, few links to the group", "Shrinking market, losses"],
        ], ["", "Cendal Mujer", "Brezo", "Cendal Re", "Lino Casa", "Cendal Kids"]),
        "<h4>3. 2026: the year the cash ran short</h4>",
        P("<b>The market.</b> Customers became more careful after the inflation of 2022 and 2023. Ultra-low-price online platforms from Asia, which "
          "sell a dress for under €10, reached 9% of Spanish online fashion sales in 2026, and second-hand apps became normal among customers "
          "under 35. At the same time costs rose: the minimum wage in Portugal went up by more than 30% between 2022 and 2026, and the "
          "workshops raised their prices by 6% in two years. Cendal absorbed part of the increase to protect them."),
        P("<b>The rules.</b> Since 2025 Spanish towns must collect textile waste separately, and the European Union has agreed that every member "
          "state must set up an extended producer responsibility scheme for textiles: brands will pay a fee for every garment they put on the "
          "market. The Spanish draft, expected for 2028, halves the fee for brands "
          "that take back and reuse (Exhibit 2). New European rules on green claims will also require "
          "brands to prove what they say about durability."),
        P("<b>The cash.</b> In 2021 the group issued a €60 million bond to refit Lino Casa and open Brezo's first stores; it matures in June 2028. "
          "The banks have told the chief financial officer, Ramon Batlle, that they will refinance €40 million of it at most, at a higher rate, "
          "and only while debt stays below 1.5 times EBITDA. With free cash flow of about €25 million a year before growth investment, "
          "and after repaying the €20 million not refinanced, Batlle counts on about €55 million for 2027 to 2029."),
        P("<b>The requests.</b> In the budget round of October 2026 the five businesses asked for €93 million for 2027 to 2029 (Exhibit 1). "
          "Brezo asked for €40 million to open 20 stores in Spain and enter France with 20 more. Two French outdoor brands opened stores in Spain in 2026, and Gironella "
          "fears that the space for a Spanish brand in France will close if Brezo waits. Cendal Re asked for €20 million for a sorting plant in "
          "Sabadell and a new platform. Mujer asked for €15 "
          "million to refit 120 stores, Kids €10 million for a new store concept and Lino Casa €8 million."),
        P("<b>Two proposals from outside the budget.</b> In November a furniture and home retailer, Mobles Duran, offered €30 million for 100% of "
          "Lino Casa, whose products its buyers in India already know. A few days later the Kids "
          "team, led by its managing director, Elena Riba, presented an alternative to its own request: close the 40 weakest of its 70 stores, "
          "which lose €3.0 million a year at store level, and sell the range in corners inside 120 Mujer stores and online. For Brezo in France, the finance team has costed two alternatives to its own stores: "
          "selling online and through corners in a French department-store chain, Maison Lefort, and a franchise offer from Cimes, a French "
          "outdoor retailer (Exhibit 2)."),
        P("<b>The workshops.</b> In December two of the partner workshops near Tangier told Cendal's head of sourcing, Núria Serra, that an online "
          "platform had offered them year-round orders at higher volumes. Serra warns that closing Kids would remove about 15% of their orders, "
          "and that a workshop left without work “will look for it elsewhere”."),
        "<h4>4. The decision</h4>",
        P("The board meets on 28 January 2027. Andrea Solé, the Lluerna Capital partner who sits on the board, "
          "wants “a focused group” before the fund can sell its stake in 2029: sell Lino Casa, close Kids and fund Brezo in full. Jordi Roura, "
          "the chair, says that Kids “is where the family started”, that a bad cycle is no reason to close it, and that Cendal Re “burns cash to "
          "please the regulators”. Gironella insists that Brezo will lose its window in France if it waits a year. Laia Puig answers that "
          "Cendal Re brings customers into the stores when footfall is falling. Batlle repeats that the "
          "group cannot fund €93 million."),
        P("Clara Roura has to present to the board a proposal in three parts:"),
        "<ol><li>A portfolio decision: the role of each of the five businesses (invest to grow, keep for cash, restructure or sell), supported by "
        "an analysis of the industry and of the group's real sources of advantage.</li>"
        "<li>An allocation of the money: how much of the €55 million, plus any proceeds from disposals, goes to each request, and how Brezo "
        "should enter France.</li>"
        "<li>A plan for 2027 to 2029 with targets in figures, its main risks and the indicators with which the board will follow it.</li></ol>",
        P("Clara knows that the numbers do not leave room for everyone. She also knows that her proposal will have to convince her father, who "
          "chairs the board, and a fund that wants to sell in two years, and that the workshops that make the five weeks possible are watching "
          "what Cendal does with Kids."),
    ],
    exhibits=[
        dict(title="Exhibit 1. Grupo Cendal: business units, 2024 and 2026",
             html=T([
                 ["Cendal Mujer", "330", "320", "11%", "190", "18%", "1%", "14%", "10%", "15"],
                 ["Brezo", "58", "85", "9%", "40", "60%", "14%", "12%", "10%", "40"],
                 ["Cendal Re", "4", "12", "−18%", "0", "100%", "25%", "5%", "18%", "20"],
                 ["Lino Casa", "47", "45", "4%", "60", "8%", "3%", "6%", "15%", "8"],
                 ["Cendal Kids", "68", "60", "−3%", "70", "15%", "−2%", "4%", "16%", "10"],
                 ["<b>Group</b>", "<b>507</b>", "<b>522</b>", "<b>7.8%</b>", "<b>360</b>", "", "", "", "", "<b>93</b>"],
             ], ["Business", "Sales 2024 (€m)", "Sales 2026 (€m)", "EBIT margin 2026", "Stores", "Online share of sales",
                 "Market growth 2027 to 2029 (% a year)", "Cendal's market share", "Largest rival's share",
                 "Investment requested 2027 to 2029 (€m)"], num=(1, 2, 3, 4, 5, 6, 7, 8, 9)) +
             P("Market shares in each business's segment in Spain; for Cendal Re the largest rival is the resale apps. Contribution margin on "
               "Mujer sales, after variable costs: 35%.")),
        dict(title="Exhibit 2. Cash and the options on the table (finance department, January 2027)",
             html=T([
                 ["Free cash flow before growth investment", "About €25m a year"],
                 ["Bond due June 2028", "€60m, €40m refinanced"],
                 ["Available for investment, 2027 to 2029", "About €55m"],
                 ["Offer for 100% of Lino Casa", "€30m (bought for €26m in 2015)"],
             ], ["Item", "Amount"]) +
             T([
                 ["Brezo Spain: 20 stores and online logistics", "18 (stores 12, at 0.6 each; logistics 6)",
                  "Each store sells €0.85m a year with a store contribution of 20%"],
                 ["Brezo France A: 20 own stores and launch campaign", "22 (stores 16, at 0.8 each; campaign 6)",
                  "Each store sells €0.9m a year at maturity with a store contribution of 15%"],
                 ["Brezo France B: online and 25 corners in Maison Lefort", "5",
                  "Sales of €12m in year 3 with a contribution of 12%; Brezo staff and tills in the corners"],
                 ["Brezo France C: franchise to Cimes, 15 stores", "1",
                  "Royalty of 8% on franchise sales of about €10m a year; Cimes sets prices and runs the stores"],
                 ["Cendal Re today", "", "Price €8.00, variable cost €5.20 per garment (credit of €3.00 included), fixed costs €6.4m a year; "
                  "1.5m garments in 2026"],
                 ["Cendal Re with sorting plant and new platform", "20 (plant 12, platform 8)",
                  "Variable cost €4.40 per garment, fixed costs €8.6m a year (depreciation included); plan of 3.2m garments in 2029"],
                 ["Cendal Kids, team plan", "4, plus 6 of one-off closure cost",
                  "Close 40 stores (sales €22m, store-level loss €3.0m a year); corners in 120 Mujer stores and online, €8m of sales, contribution 15%"],
                 ["Cendal Kids, full closure", "14 of one-off closure cost", "Ends the loss; removes about 15% of the workshops' orders"],
             ], ["Option", "Investment (€m)", "Expected result"]) +
             P("Textile waste rules: a producer fee of about €0.05 per garment put on the Spanish market from 2028, halved for brands with an "
               "approved take-back and reuse scheme. The group puts about 40 million garments a year on the market.")),
        dict(title="Exhibit 3. Voices of the organisation (interviews by the CEO, January 2027)",
             html=T([
                 ["Jordi Roura, chair", "Kids is where the family started. You do not close your grandmother's shop because of two bad years."],
                 ["Andrea Solé, Lluerna Capital", "Five businesses, and one of them earns almost all the profit. A focused group is worth more, to us "
                  "and to any buyer in 2029."],
                 ["Pau Gironella, Brezo", "Two French brands have opened in Barcelona this year. If we wait a year, the window in France closes."],
                 ["Laia Puig, Cendal Re", "Every garment we take back brings a customer into a Mujer store. Judge us on what we bring, not only on "
                  "what we lose."],
                 ["Núria Serra, head of sourcing", "Our workshops are our real asset. Take away Kids and some of them will look for work elsewhere."],
                 ["Óscar Medina, Lino Casa store manager", "We don't feel part of Cendal. Our suppliers, our card and our customers are different."],
             ], ["Who", "What they said"])),
    ],
    questions=[
        # ---------------------------------------------------------------- 1
        dict(pts=1.25, topic="Five forces, competitive strategy and entry barriers",
             stem="Taking into account the competitive environment in which Grupo Cendal operates, in 2027: <b>1.1</b> Identify the most suitable "
                  "model from the course to evaluate the attractiveness of mid-priced women's fashion retail in Spain, explain it and apply it, "
                  "concluding on the attractiveness of the industry for Cendal Mujer (35%). <b>1.2</b> Identify the competitive strategy that Cendal "
                  "Mujer follows, using Porter's generic strategies and Bowman's strategy clock, and support it with evidence from the case (30%). "
                  "<b>1.3</b> Define which entry barriers protect Cendal Mujer and how the group can raise them (35%).",
             answer=H("Structure") + P("Three parts, weighted 35/30/35: the five forces with a verdict on attractiveness; Mujer's generic strategy "
                                       "and its route on Bowman's clock, with evidence; the barriers that protect Mujer and how to raise them.") +
             H("1.1 The model: Porter's five forces") +
             P("The five forces explain how much profit an industry leaves to the firms in it: rivalry among competitors, threat of new entrants, "
               "threat of substitutes, and the bargaining power of buyers and of suppliers. The stronger the forces, the lower the average return. "
               "Industry: <b>mid-priced women's fashion retail in Spain</b>, the market of Cendal Mujer.") +
             UL([
                 "<b>Rivalry: high.</b> The market grows about 1% a year, so a firm grows only by taking sales from another. The large Spanish "
                 "groups and the international chains sell in the same streets; Mujer's own sales fell from €330m to €320m. Fashion dates quickly, "
                 "which pushes markdowns (only about 60% of garments sell at full price in the industry).",
                 "<b>Threat of entry: high online, lower in stores.</b> Ultra-low-price Asian platforms reached 9% of online fashion sales without "
                 "a single store. A national store network, by contrast, takes years and capital.",
                 "<b>Substitutes: medium and rising.</b> Second-hand apps, normal among customers under 35, and buying fewer garments.",
                 "<b>Buyer power: high.</b> Customers buy little each, but switching costs are nil, prices are easy to compare online, and "
                 "inflation taught them to hunt for discounts.",
                 "<b>Supplier power: low in general, medium for Cendal.</b> Asian garment makers are many and interchangeable; Cendal's 35 near-shore "
                 "workshops are not, platforms now court them, and they raised prices 6% in two years.",
             ]) +
             RECO("Verdict: an <b>unattractive industry on average</b> (flat demand, many rivals, powerful buyers), attractive only for a firm whose "
                  "difference the forces cannot erode. Mujer's 11% EBIT margin in a market where customers trade down shows it has one.") +
             H("1.2 Mujer's strategy: focused differentiation, a hybrid on Bowman's clock") +
             P("In Porter's terms Mujer follows <b>differentiation with a focused scope</b>: a distinct offer for one segment, women aged 30 to 55 "
               "in mid-priced fashion, not the whole market. Evidence:") +
             UL([
                 "<b>A distinct offer</b>: “the five weeks”, against about twenty for rivals buying in Asia, so collections are fresher and follow "
                 "what sells.",
                 "<b>Customers value it</b>: 78% of garments sold at full price against about 60% in the industry; leader of the segment with 14% "
                 "against 10%.",
                 "<b>Knowledge of the customer</b>: the Club's 3.1 million members feed the design team every Monday.",
             ]) +
             P("On Bowman's clock it sits on the <b>hybrid route</b> (route 3): a moderate price with high perceived value. It is not cost "
               "leadership: near-shore workshops are dearer than Asia and Cendal absorbs part of their price rises.") +
             H("1.3 Entry barriers and how to raise them") +
             UL([
                 "<b>The workshop network</b>: fifteen years of trust, on-time payment and year-round work; a rival cannot buy it.",
                 "<b>Customer data</b>: 3.1 million Club members and weekly purchase data that shape the collection.",
                 "<b>Store network and logistics</b>: 190 stores restocked twice a week from one hub.",
             ]) +
             P("They are high for a new store chain but <b>low against online platforms</b>, which do not need to cross them: they compete on price, "
               "not freshness. To raise them:") +
             UL([
                 "Keep the workshops full all year, which weighs in the Kids decision (15% of their orders).",
                 "Turn the Club into a switching cost: personalised offers, and Cendal Re credits paid in Club points.",
                 "Refit the stores (the €15m request) so that they remain the place where the five weeks are seen.",
                 "Prove durability and origin under the new green-claims rules, which low-price platforms cannot.",
             ]) +
             RECO("Mujer's barriers live in its supply chain and its customer data, not in its stores; the group must protect them before it funds "
                  "anything else.")),
        # ---------------------------------------------------------------- 2
        dict(pts=1.25, topic="PESTEL and SWOT of the group",
             stem="Taking into account the environment in which Grupo Cendal operates: <b>2.1</b> Apply the PESTEL model to the group's environment "
                  "in 2027 and indicate, for each factor, which of the five businesses it affects most and whether it is an opportunity or a threat "
                  "(50%). <b>2.2</b> Elaborate a SWOT diagnosis of the group as a whole and draw from it the two strategic priorities that follow "
                  "(50%).",
             answer=H("Structure") + P("A PESTEL table with the effect on each business, then a SWOT whose strengths and weaknesses are internal "
                                       "and whose opportunities and threats come from the PESTEL and the five forces, and two priorities drawn "
                                       "from crossing them.") +
             H("2.1 PESTEL in 2027") + P("PESTEL sorts the macro-environment into six families of factors that the firm cannot control but must "
                                          "anticipate.") +
             T([
                 ["Political", "EU textile strategy; Spain must set up producer responsibility for textiles; trade tension raises the appeal of "
                  "near-shore sourcing.", "Cendal Re, Mujer", "Opportunity"],
                 ["Economic", "Households still price-sensitive after the 2022 and 2023 inflation; Portuguese minimum wage up over 30%; higher "
                  "interest rates on the bond refinancing.", "Mujer, Kids, the group's cash", "Threat"],
                 ["Social", "Falling births; outdoor and athleisure as everyday wear; second-hand normal among the under 35s.",
                  "Kids (threat), Brezo and Cendal Re (opportunity)", "Both"],
                 ["Technological", "E-commerce, platform apps and data; ultra-low-price platforms selling from Asia.",
                  "Brezo (60% online), Mujer", "Both"],
                 ["Ecological", "Textile waste and the climate cost of fast fashion; customers ask for durable garments.",
                  "Cendal Re, Mujer", "Opportunity"],
                 ["Legal", "Separate textile collection since 2025; fee of about €0.05 per garment from 2028, halved with take-back; rules on "
                  "ecodesign and green claims.", "Every business; Cendal Re cuts the cost", "Opportunity with compliance cost"],
             ], ["Factor", "In 2027", "Businesses most affected", "For Cendal"]) +
             RECO("The environment favours what is near, durable and circular (Brezo, Cendal Re, the workshops) and punishes children's wear and "
                  "mid-priced fashion that competes on price.") +
             H("2.2 SWOT of Grupo Cendal") +
             T([
                 ["<b>Strengths</b>: five-week cycle with 35 loyal near-shore workshops; 3.1m Club members and weekly data; Mujer leads its "
                  "segment (14% against 10%) with an 11% margin; Brezo leads a segment growing 14%; take-back network in 190 stores.",
                  "<b>Weaknesses</b>: 86% of EBIT from one business in a market growing 1%; two units losing money (Cendal Re, Kids); Lino Casa "
                  "unconnected to the group; €60m bond with only €40m refinanced; €93m of requests against €55m."],
                 ["<b>Opportunities</b>: athleisure growth and a window in France; second-hand market growing 25%; producer fee halved for "
                  "take-back schemes; near-shoring in fashion; buyer for Lino Casa at €30m.",
                  "<b>Threats</b>: ultra-low-price platforms (9% of online fashion); falling births; cost inflation at the workshops; platforms "
                  "courting the workshops; French brands entering Spain; a fund that wants to exit in 2029."],
             ], ["Helpful", "Harmful"]) +
             P("Crossing the quadrants gives the two priorities:") +
             UL([
                 "<b>Strengths with opportunities</b>: put the money where the workshops and the Club meet growth, Brezo and Cendal Re, and use "
                 "the take-back network to turn the new rules into an advantage.",
                 "<b>Weaknesses against threats</b>: reduce dependence and cash drain: sell what has no link to the group (Lino Casa) and shrink "
                 "Kids to a profitable size without emptying the workshops.",
             ]) +
             RECO("The SWOT says the group's problem is not the environment but the portfolio: strong capabilities spread over businesses that "
                  "do not all use them.")),
        # ---------------------------------------------------------------- 3
        dict(pts=1.25, topic="Value chain and VRIO: the group's real advantage",
             stem="Understanding where Grupo Cendal creates value: <b>3.1</b> Explain the value chain model and use it to locate the activities "
                  "in which Cendal Mujer creates its advantage (30%). <b>3.2</b> Apply the VRIO test to at least three resources or capabilities of "
                  "the group and conclude which of them give a sustainable competitive advantage (40%). <b>3.3</b> Show which of the five "
                  "businesses use those resources and what this implies for the composition of the portfolio (30%).",
             answer=H("Structure") + P("The value chain to locate where value is created; the four VRIO questions on the key resources; then "
                                       "resources matched to businesses, which is the test of fit for the portfolio.") +
             H("3.1 The value chain") +
             P("Porter's value chain splits the firm into primary activities (inbound logistics, operations, outbound logistics, marketing and "
               "sales, service) and support activities (infrastructure, human resources, technology, procurement). Advantage comes from activities "
               "done better or more cheaply than rivals, and from the links between them. In Mujer:") +
             UL([
                 "<b>Procurement and operations</b>: 35 near-shore workshops paid at 30 days and given work all year: the five-week cycle.",
                 "<b>Technology</b>: the design studio of 60 people and the Club data that reach it every Monday.",
                 "<b>Outbound logistics</b>: one hub restocking 190 stores twice a week; small first orders repeated only if they sell.",
                 "<b>Marketing and sales</b>: stores in city centres and the Club; 78% of garments sold at full price.",
                 "<b>Service</b>: take-back of used garments in the stores, the start of Cendal Re.",
             ]) +
             RECO("The advantage is a <b>linkage</b>: data, design, workshops and logistics working as one loop. No single activity explains it.") +
             H("3.2 VRIO") +
             T([
                 ["Workshop network and the five-week cycle", "Yes: fresher collections, fewer markdowns", "Yes: rivals need 20 weeks",
                  "Yes: fifteen years of trust, hard to buy", "Yes: studio, hub and data built around it", "<b>Sustained advantage</b>"],
                 ["Cendal Club and its weekly data", "Yes", "Partly: other chains have clubs", "Partly", "Yes, in four of five businesses",
                  "Temporary advantage"],
                 ["Take-back in stores and resale", "Yes: traffic and the new rules", "Yes, today", "No: copyable in a few years",
                  "Partly: still loses money", "Temporary advantage"],
                 ["Logistics hub and store network", "Yes", "No", "No", "Yes", "Competitive parity"],
             ], ["Resource", "Valuable", "Rare", "Hard to imitate", "Organised", "Result"]) +
             RECO("Only the workshop network, with the studio and hub organised around it, passes all four tests. It depends on volume: the "
                  "workshops stay loyal because Cendal fills them all year.") +
             H("3.3 Which businesses use them, and what it means for the portfolio") +
             T([
                 ["Cendal Mujer", "Yes", "Yes", "Yes", "Core"],
                 ["Brezo", "Yes", "Yes", "Yes", "Strong fit"],
                 ["Cendal Re", "No (uses Mujer's garments)", "Yes", "Yes (take-back in Mujer)", "Fit through Mujer"],
                 ["Cendal Kids", "Yes (15% of orders)", "Yes", "Yes", "Fit, but losing money"],
                 ["Lino Casa", "No: Asia, six months", "No: own card", "Hub only", "No fit"],
             ], ["Business", "Workshops and studio", "Club", "Hub and stores", "Fit"]) +
             UL([
                 "Four businesses use the sustained advantage or feed it. Brezo is the clearest case of a business that wins because it is part of "
                 "Cendal.",
                 "Kids is weak as a market but useful as a source of volume for the workshops: shrinking it is safer than closing it.",
                 "Lino Casa uses only the hub; the group adds nothing to it, as its store manager says. A parent that sells furniture and already "
                 "buys in India would add more.",
             ]) +
             RECO("Cendal's corporate advantage is near-shore speed plus the Club. The portfolio should keep the businesses that use it and sell "
                  "the one that does not.")),
        # ---------------------------------------------------------------- 4
        dict(pts=1.25, topic="BCG matrix and industry life cycle",
             stem="A good tool to understand the balance of Grupo Cendal's portfolio is the BCG growth/share matrix, which can be related to the "
                  "industry life cycle. With the data of Exhibit 1: <b>4.1</b> Calculate the relative market share of each business, place the "
                  "five in the matrix and indicate the weight of each in group sales and EBIT (40%). <b>4.2</b> Indicate the stage of the industry "
                  "life cycle in which each business competes, with the reasons (30%). <b>4.3</b> Explain what the matrix recommends for each "
                  "business and how cash should flow between them, and point out one limitation of the matrix in Cendal's case (30%).",
             answer=H("Structure") + P("The axes and the numbers first, then the placement in a table; the life cycle stage of each market; "
                                       "the strategy and cash flows the matrix suggests, and its limit.") +
             H("4.1 Placing the businesses") +
             P("The BCG matrix places each business by <b>market growth</b> (vertical, cut near 10%) and <b>relative market share</b> (horizontal, "
               "own share divided by the largest rival's, cut at 1). Bubble size shows sales.") +
             WORK(
                 STEP("Relative market share", "Cendal's share over the largest rival's share (Exhibit 1).",
                      f="relative share = Cendal's share ÷ largest rival's share",
                      calc=["Cendal Mujer  = 14 / 10 = 1.40",
                            "Brezo         = 12 / 10 = 1.20",
                            "Cendal Re     = 5 / 18 = 0.28",
                            "Lino Casa     = 6 / 15 = 0.40",
                            "Cendal Kids   = 4 / 16 = 0.25"],
                      r="Only Mujer and Brezo lead their segments."),
                 STEP("EBIT by business", "Sales 2026 times the EBIT margin.",
                      f="EBIT = sales 2026 × EBIT margin",
                      calc=["Cendal Mujer  = 320 × 11% = 35.2 €m",
                            "Brezo         = 85 × 9% = 7.65 €m",
                            "Cendal Re     = 12 × −18% = −2.16 €m",
                            "Lino Casa     = 45 × 4% = 1.8 €m",
                            "Cendal Kids   = 60 × −3% = −1.8 €m",
                            "group EBIT    = 35.2 + 7.65 − 2.16 + 1.8 − 1.8 = 40.7 €m"]),
                 STEP("Weights", "Share of group sales and EBIT, and Brezo's growth.",
                      calc=["Mujer sales   = 320 / 522 = 61%",
                            "Mujer EBIT    = 35.2 / 40.7 = 86%",
                            "Brezo sales   = 85 / 522 = 16%",
                            "Brezo EBIT    = 7.65 / 40.7 = 19%",
                            "Brezo growth  = 85 / 58 = 1.47, so +47% in two years",
                            "star and question mark = (85 + 12) / 522 = 19%",
                            "the two dogs  = (45 + 60) / 522 = 20%"],
                      r="86% of the profit comes from one business in a market growing 1%.")) +
             T([
                 ["Cendal Mujer", "1.40", "1%", "Cash cow", "61%", "35.2"],
                 ["Brezo", "1.20", "14%", "Star", "16%", "7.65"],
                 ["Cendal Re", "0.28", "25%", "Question mark", "2%", "−2.16"],
                 ["Lino Casa", "0.40", "3%", "Dog", "9%", "1.8"],
                 ["Cendal Kids", "0.25", "−2%", "Dog", "11%", "−1.8"],
             ], ["Business", "Relative share", "Market growth", "Quadrant", "Share of sales", "EBIT 2026 (€m)"], num=(1, 2, 4, 5)) +
             H("4.2 Industry life cycle") +
             UL([
                 "<b>Mujer, maturity</b>: growth of 1%, many rivals, competition on price and markdowns.",
                 "<b>Brezo, growth</b>: market up 14% a year, new rivals entering (French brands), sales up 47% in two years.",
                 "<b>Cendal Re, introduction moving into growth</b>: market up 25%, no dominant model yet, rules still being written, losses.",
                 "<b>Lino Casa, maturity</b>: growth of 3%, a leader with 15% and falling sales for Lino Casa.",
                 "<b>Kids, decline</b>: market shrinking 2% a year with births; firms exit or harvest.",
             ]) +
             RECO("The two matrices agree: the cash cow is mature, the star is in growth, the question mark is young, and the two dogs sit in "
                  "maturity and decline.") +
             H("4.3 What the matrix recommends, and its limit") +
             UL([
                 "<b>Mujer, cash cow</b>: hold with maintenance investment (the refit) and use its cash to fund the others.",
                 "<b>Brezo, star</b>: invest to keep the lead; it will be the next cash cow when its market slows.",
                 "<b>Cendal Re, question mark</b>: choose: invest selectively to win share or leave.",
                 "<b>Lino Casa and Kids, dogs</b>: no growth investment; harvest, restructure or divest.",
                 "<b>Cash flow</b>: from Mujer to Brezo first, then in stages to Cendal Re; the €18m asked by the dogs is the first cut.",
             ]) +
             P("<b>Limitation</b>: the matrix treats each business as standalone. Cendal Re's value is partly inside Mujer (38% of returners buy "
               "new the same day), and Kids keeps 15% of the workshops' orders. A dog can still matter to the star.") +
             RECO("Fund the star, feed the question mark in stages, and decide the dogs one by one, looking at their links and not only at their "
                  "quadrant.")),
        # ---------------------------------------------------------------- 5
        dict(pts=1.25, topic="Diversification and restructuring: Lino Casa and Cendal Kids",
             stem="Taking into account how the group was built: <b>5.1</b> Explain the difference between related and unrelated diversification, "
                  "classify each of Cendal's businesses and conclude whether the purchase of Lino Casa made sense (30%). <b>5.2</b> Evaluate the "
                  "€30 million offer for Lino Casa: what multiple of its profit and its sales it represents, and whether Cendal is the best owner "
                  "of the business (30%). <b>5.3</b> Compare in figures three options for Cendal Kids (the €10 million request, full closure and "
                  "the team's plan), recommend one and explain how it answers the positions of the chair and of Lluerna Capital (40%).",
             answer=H("Structure") + P("Theory of diversification and the classification; the numbers of the Lino Casa offer and the "
                                       "best-owner test; the three Kids options side by side and the recommendation.") +
             H("5.1 Related and unrelated diversification") +
             P("<b>Related</b> diversification enters businesses that share resources, capabilities or customers with the existing ones, so the "
               "parent adds value through synergies. <b>Unrelated</b> diversification enters businesses with no such links; it spreads risk, but "
               "shareholders can do that themselves, so it rarely creates value.") +
             UL([
                 "<b>Brezo</b>: related; same studio, workshops, Club and hub.",
                 "<b>Cendal Kids</b>: related; same studio, workshops and Club.",
                 "<b>Cendal Re</b>: related, and forward into the life of the garment; it lives on Mujer's stores and customers.",
                 "<b>Lino Casa</b>: related only in name (“textiles”); it buys in Asia on six-month cycles, has its own card and shares only the hub.",
             ]) +
             RECO("Lino Casa was in practice an unrelated purchase: it spread risk but used none of the five weeks.") +
             H("5.2 The offer for Lino Casa") +
             WORK(STEP("Price of the offer", "The €30m against what Lino Casa earns and sells (Exhibit 1).",
                       calc=["EBIT              = 45 × 4% = 1.8 €m",
                             "multiple of EBIT  = 30 / 1.8 = 16.7 times",
                             "multiple of sales = 30 / 45 = 0.67 times",
                             "sales change      = 45 / 47 − 1 = −4%",
                             "against 2015 cost = 30 / 26 = 1.15"],
                       r="16.7 times EBIT for a business whose sales fall 4%, and 15% above what Cendal paid.")) +
             UL([
                 "Keeping it, Cendal would need almost 17 years of today's profit to earn what Mobles Duran pays now, and it would still have to fund "
                 "the €8m request.",
                 "<b>Best owner</b>: Mobles Duran sells beds and sofas next to bedding and curtains and its buyers already work in India: it adds "
                 "more to Lino Casa than Cendal, which shares only a hub.",
             ]) +
             H("5.3 Three options for Kids") +
             WORK(STEP("Team plan", "Close 40 stores, add corners (Exhibit 2).",
                       calc=["EBIT after closures = −1.8 + 3.0 = 1.2 €m",
                             "corners             = 8 × 15% = 1.2 €m",
                             "Kids EBIT           = 1.2 + 1.2 = 2.4 €m",
                             "Kids sales          = 60 − 22 + 8 = 46 €m",
                             "margin              = 2.4 / 46 = 5.2%",
                             "payback of closures = 6 / 3.0 = 2 years"]),
                  STEP("Full closure", "Ends the €1.8m loss at a one-off cost of €14m.",
                       calc=["payback             = 14 / 1.8 = 7.8 years"])) +
             T([
                 ["€10m request", "10", "−1.8, no forecast", "Keeps 15% of workshop orders", "Money into a declining market"],
                 ["Full closure", "14", "0", "Workshops lose 15% of orders", "Payback 7.8 years; harms the core advantage"],
                 ["Team plan", "10 (4 + 6)", "+2.4 (5.2%)", "Keeps most of the volume", "Payback 2 years"],
             ], ["Option", "Cash (€m)", "Kids EBIT (€m)", "Workshops", "Verdict"]) +
             UL([
                 "<b>To the chair</b>: Kids survives, smaller and profitable; the decline is structural, not a bad cycle.",
                 "<b>To Lluerna</b>: the loss stops in two years, and focus comes from selling Lino Casa, not from weakening the workshops.",
             ]) +
             RECO("Sell Lino Casa for €30m (divestment) and restructure Kids with the team's plan (retrenchment): same cash as the request, a "
                  "profit instead of a loss.")),
        # ---------------------------------------------------------------- 6
        dict(pts=1.25, topic="Circular economy, ESG and stakeholders: Cendal Re",
             stem="Based on the current reality of fashion companies and their stakeholders: <b>6.1</b> Is Cendal Re a cost of complying with the "
                  "regulation or a possible source of competitive advantage? Explain it with the concepts of circular economy and shared value "
                  "(30%). <b>6.2</b> Calculate Cendal Re's break-even today and with the sorting plant, the volume from which the plant pays off "
                  "and the value Cendal Re brings to the rest of the group, and recommend how to fund it (40%). <b>6.3</b> Identify the main "
                  "stakeholders of the portfolio decision, classify them by power and interest and propose how to manage each (30%).",
             answer=H("Structure") + P("A clear answer to 6.1 with its condition; the unit economics of Cendal Re standalone and for the group; "
                                       "then a power and interest grid with one action per stakeholder.") +
             H("6.1 Compliance cost or advantage?") +
             P("A <b>circular economy</b> keeps products and materials in use for as long as possible (reuse, repair, recycling) instead of the "
               "linear take, make, throw away. <b>Shared value</b> means creating economic value by solving a social or environmental problem. "
               "Cendal Re can be either a cost or an advantage; it is an advantage if three conditions hold:") +
             UL([
                 "<b>It is part of the business model</b>: take-back happens in Mujer stores and the credit is spent there.",
                 "<b>It lowers a cost the rules will impose</b>: the producer fee is halved for brands with a reuse scheme.",
                 "<b>Its proof is hard to copy</b>: durable near-shore garments that resell at €8, while ultra-low-price garments have no second "
                 "life to sell.",
             ]) +
             RECO("A source of advantage, if it is run as part of Mujer and not as a standalone platform.") +
             H("6.2 The numbers") +
             WORK(
                 STEP("Today", "Price €8.00, variable cost €5.20, fixed costs €6.4m (Exhibit 2).",
                      calc=["contribution  = 8.00 − 5.20 = 2.80 € a garment",
                            "EBIT 2026     = 1.5 × 2.80 − 6.4 = −2.2 €m",
                            "break-even    = 6.4 / 2.80 = 2.29 m garments"]),
                 STEP("With the plant", "Variable cost €4.40, fixed costs €8.6m.",
                      calc=["contribution  = 8.00 − 4.40 = 3.60 € a garment",
                            "break-even    = 8.6 / 3.60 = 2.39 m garments",
                            "at 1.5 m      = 1.5 × 3.60 − 8.6 = −3.2 €m",
                            "at 3.2 m      = 3.2 × 3.60 − 8.6 = 2.9 €m"]),
                 STEP("When the plant pays off", "Extra fixed cost against extra margin per garment.",
                      calc=["extra fixed   = 8.6 − 6.4 = 2.2 €m",
                            "extra margin  = 3.60 − 2.80 = 0.80 € a garment",
                            "pays off from = 2.2 / 0.80 = 2.75 m garments"]),
                 STEP("Value for the group", "New purchases by returners, at Mujer's 35% contribution, plus the fee saved.",
                      calc=["Mujer sales   = 420,000 × 38% × 45 = 7,182,000 €",
                            "contribution  = 7.18 × 35% = 2.5 €m",
                            "producer fee  = 40 × 0.05 = 2.0 €m a year",
                            "fee saved     = 2.0 × 50% = 1.0 €m",
                            "net for group = −2.2 + 2.5 + 1.0 = 1.3 €m"],
                      r="Standalone it loses €2.2m; for the group it adds about €1.3m a year.")) +
             RECO("Fund it in stages: the €8m platform now to grow volume; the €12m plant only when volume passes 2.75 million garments, because "
                  "below that it makes the loss larger.") +
             H("6.3 Stakeholders") +
             T([
                 ["Roura family and the chair", "High", "High", "Manage closely: Kids kept and the family's role explained"],
                 ["Lluerna Capital", "High", "High", "Manage closely: margin path and exit value for 2029"],
                 ["Banks", "High", "Medium", "Keep satisfied: debt below 1.5 times EBITDA, a cash cushion"],
                 ["Partner workshops", "Medium (critical resource)", "High", "Involve: volume plan for three years"],
                 ["Employees of Kids and Lino Casa", "Low to medium", "High", "Keep informed: moves to corners and Brezo stores; Lino team "
                  "goes with the business"],
                 ["Regulators", "High", "Low", "Keep satisfied: an approved take-back scheme by 2028"],
             ], ["Stakeholder", "Power", "Interest", "How to manage"]) +
             RECO("The workshops have little formal power but hold the sustained advantage: they are the stakeholder the board is most likely to "
                  "forget.")),
        # ---------------------------------------------------------------- 7
        dict(pts=1.25, topic="International expansion: CAGE distance and entry mode for Brezo",
             stem="Brezo wants to enter France in 2027. <b>7.1</b> Apply the CAGE framework to measure the distance between Spain and France for "
                  "Brezo and conclude whether France is a good first market (30%). <b>7.2</b> Compare the three entry options of Exhibit 2 (own "
                  "stores, online with corners in Maison Lefort, franchise to Cimes) in investment, yearly contribution, payback, control and risk "
                  "(40%). <b>7.3</b> Using the MIT CISR digital business models, explain which model Brezo follows today and which entry option "
                  "preserves it, and recommend how Brezo should enter France (30%).",
             answer=H("Structure") + P("CAGE dimension by dimension with a verdict; the three options in numbers and in control and risk; then "
                                       "the digital model as the deciding criterion.") +
             H("7.1 CAGE distance") +
             P("Ghemawat's CAGE framework measures the distance between two countries on four dimensions: cultural, administrative, geographic and "
               "economic. The smaller the distance, the easier it is to transfer the business model.") +
             T([
                 ["Cultural", "Different language, similar lifestyle; outdoor sports popular in both; French brands are strong at home", "Low to medium"],
                 ["Administrative", "EU single market and the euro; same consumer and textile rules", "Low"],
                 ["Geographic", "Trucks from Sabadell reach Toulouse and Lyon in a day; workshops in Portugal and Morocco serve both", "Low"],
                 ["Economic", "Higher incomes and higher rents and wages; a larger outdoor market", "Low to medium"],
             ], ["Dimension", "Spain and France for Brezo", "Distance"]) +
             RECO("France is a natural first market: close on every dimension, with the five-week cycle intact. The risk is not distance but "
                  "competition from strong local brands.") +
             H("7.2 The three options") +
             WORK(
                 STEP("Option A, own stores", "20 stores at €0.8m plus a €6m campaign; €0.9m sales each at 15%.",
                      calc=["investment    = 20 × 0.8 + 6 = 22 €m",
                            "contribution  = 20 × 0.9 × 15% = 2.7 €m a year",
                            "payback       = 22 / 2.7 = 8.1 years"]),
                 STEP("Option B, online and corners", "€5m; €12m of sales in year 3 at 12%.",
                      calc=["contribution  = 12 × 12% = 1.44 €m a year",
                            "payback       = 5 / 1.44 = 3.5 years"]),
                 STEP("Option C, franchise", "€1m; 8% royalty on €10m of franchise sales.",
                      calc=["royalty       = 10 × 8% = 0.8 €m a year",
                            "payback       = 1 / 0.8 = 1.25 years"])) +
             T([
                 ["A: own stores", "22", "2.7", "8.1 years", "Full", "High: fixed costs in an untested market"],
                 ["B: online and corners", "5", "1.44", "3.5 years", "High: own staff, tills and data", "Medium: depends on Lefort's traffic"],
                 ["C: franchise to Cimes", "1", "0.8", "1.25 years", "Low: Cimes sets prices", "Brand risk; Cimes learns the business"],
             ], ["Option", "Investment (€m)", "Contribution (€m a year)", "Payback", "Control", "Risk"], num=(1, 2)) +
             H("7.3 The digital model and the recommendation") +
             P("The MIT CISR framework crosses <b>knowledge of the end customer</b> (partial or complete) with <b>business design</b> (value chain "
               "or ecosystem): Supplier, Omnichannel, Modular producer and Ecosystem driver.") +
             UL([
                 "Brezo today is <b>Omnichannel</b>: it controls its value chain (studio, workshops, hub) and knows its customer completely (60% "
                 "online, Club data).",
                 "Option B keeps it: Brezo sells online and through its own staff and tills, so French customers enter the Club.",
                 "Option C moves it towards <b>Supplier</b> in France: Cimes owns the customer, the price and the data.",
                 "Option A keeps it too, but pays four times as much to learn the same things.",
             ]) +
             RECO("Enter with option B: €5m, payback 3.5 years and the customer data kept. Open own flagship stores in Paris and Lyon only if "
                  "year-3 sales reach the €12m target. Use the €17m saved against the original €22m to protect the group's cash.")),
        # ---------------------------------------------------------------- 8
        dict(pts=1.25, topic="Integrating question: strategic plan 2027-2029",
             stem="Based on the business situation described in the case and all the knowledge acquired throughout the course: <b>8.1</b> What is "
                  "your final strategic recommendation to Clara Roura for the 28 January board? Make a qualitative and quantitative proposal for "
                  "2027 to 2029: the role of each business, the allocation of the available money and the targets in figures (80%). <b>8.2</b> "
                  "Identify the three main risks of your plan and the indicators, with their targets, that the board should track every quarter "
                  "(20%).",
             answer=H("Structure") + P("Recommendation in one sentence; the diagnosis behind it; roles and money in a table; the numbers with "
                                       "their assumptions; then the risks and a short scorecard.") +
             H("8.1 Recommendation") +
             RECO("Focus Cendal on the businesses that use the five weeks and the Club: sell Lino Casa, shrink Kids into Mujer, grow Brezo in Spain "
                  "and enter France light, and fund Cendal Re in stages.") +
             P("<b>Diagnosis</b>: an unattractive industry where Mujer wins through a sustained advantage (workshops plus data); 86% of the profit "
               "in one cash cow; a star (Brezo), a question mark worth more to the group than alone (Cendal Re), one unrelated dog (Lino Casa) and "
               "one related dog in decline (Kids); €93m of requests against €55m.") +
             WORK(
                 STEP("Money", "Three years of free cash flow less the unrefinanced bond, plus the sale.",
                      calc=["from operations = 3 × 25 − (60 − 40) = 55 €m",
                            "with Lino Casa  = 55 + 30 = 85 €m",
                            "committed       = 15 + 23 + 8 + 10 = 56 €m",
                            "with the plant  = 56 + 12 = 68 €m",
                            "cushion         = 85 − 68 = 17 €m"]),
                 STEP("Pro forma 2026", "Without Lino Casa and the 40 Kids stores.",
                      calc=["EBIT   = 40.7 − 1.8 + 3.0 = 41.9 €m",
                            "sales  = 522 − 45 − 22 = 455 €m",
                            "margin = 41.9 / 455 = 9.2%"]),
                 STEP("Additions by 2029", "Exhibit 2 figures; Mujer held flat.",
                      calc=["Brezo Spain   = 20 × 0.85 × 20% = 3.4 €m",
                            "Brezo France  = 12 × 12% = 1.44 €m",
                            "Cendal Re     = 2.9 + 2.2 = 5.1 €m",
                            "Kids corners  = 8 × 15% = 1.2 €m",
                            "EBIT 2029     = 41.9 + 3.4 + 1.4 + 5.1 + 1.2 = 53.0 €m",
                            "Re sales 2029 = 3.2 × 8 = 25.6 €m",
                            "sales 2029    = 455 + 17 + 12 + 13.6 + 8 = 505.6 €m",
                            "margin 2029   = 53.0 / 505.6 = 10.5%"],
                      r="About €506m of sales and €53m of EBIT (10.5%) in 2029, without counting Brezo's online growth.")) +
             T([
                 ["Cendal Mujer", "Cash cow: defend and fund the group", "15", "15"],
                 ["Brezo", "Star: 20 stores in Spain, France online and corners", "40", "23 (18 + 5)"],
                 ["Cendal Re", "Question mark: staged bet", "20", "8 now, 12 when volume passes 2.75m"],
                 ["Cendal Kids", "Restructure: 30 stores, corners, online", "10", "10 (4 + 6)"],
                 ["Lino Casa", "Sell for €30m", "8", "0"],
             ], ["Business", "Role", "Requested (€m)", "Proposed (€m)"], num=(2,)) +
             UL([
                 "<b>To the chair</b>: Kids stays and the workshops keep their volume.",
                 "<b>To Lluerna</b>: margin from 7.8% to about 10.5%, a group focused on one advantage, and a stronger story for 2029.",
                 "<b>To the banks</b>: €17m of cushion and no new debt.",
             ]) +
             H("8.2 Risks and indicators") +
             T([
                 ["Mujer loses ground to low-price platforms", "Mujer full-price sell-through and EBIT margin", "≥ 75% and ≥ 11%"],
                 ["Workshops leave", "Workshops active and months with orders", "35 workshops, 12 months a year"],
                 ["France or Cendal Re miss their plans", "Brezo France sales; Cendal Re garments", "€12m in year 3; 2.75m before the plant"],
                 ["Group results", "Group EBIT margin and debt to EBITDA", "≥ 10% by 2029; below 1.5 times"],
             ], ["Risk", "Indicator", "Target"]) +
             RECO("If France misses €6m in year 2 or Cendal Re stays below 2m garments in 2028, stop the next tranche and return to the board.")),
    ],
)


CASES = [CENDAL]
