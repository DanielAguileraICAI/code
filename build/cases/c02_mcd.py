"""Course material: the teacher's class case (Termoibérica), the class cases with their discussion questions, the slide questions,
plus a theory quick-check (new). Statements are summarised and translated; model answers are written for this page."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

MCD = dict(
    id="qz-c02", kind="course", order=2,
    title="McDonald's: the external environment and its international strategy",
    toc="McDonald's (class case)",
    top=[3, 9, 6],
    meta="External analysis, competitive position, international strategy, 10 points",
    card=dict(sector="Fast food", type="External analysis and international strategy",
              brief="In 2015 the world's largest restaurant company had gone from best to worst Dow stock, lost millennials to fast-casual chains and came last in customer satisfaction.",
              ask="Which trends threaten its advantage, where does it stand against rivals, and does its international strategy work?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="McDonald's case, class case",
             title="McDonald's: the burger giant looks for its way back",
             sub="Case on the external environment, competitive position and international strategy"),
    source="The class case of module 2, with the course's three discussion questions; points were added here for practice. The statement "
           "summarises the class case (a published business-school case, set in September 2015) in the course format and in our own words; the "
           "figures and exhibits are the case's own.",
    context=[
        "<h4>1. McDonald's: from San Bernardino to the world</h4>",
        "<p>On 1 September 2015 Steve Easterbrook had been chief executive of McDonald's, the largest restaurant company in the world, for six months. "
        "He had taken over in March from Don Thompson, a colleague with whom he had climbed the ladder for years and who stepped down in January. "
        "Easterbrook had hoped to inherit the company at its peak; he found a giant that needed to get back on its feet.</p>",
        "<p>The fall had been fast. In 2011 McDonald's was the best of the 30 stocks in the Dow Jones index, with a total shareholder return of 34.7%; "
        "in 2012 it was the worst, at minus 10.75%. In October 2012 monthly sales fell 1.8%, the first monthly drop since 2003, and that year operating "
        "income grew only 1% against a goal of 6 to 7%. In 2014 net income fell almost 15% to $4.76 billion and like-for-like sales fell over a full "
        "year for the first time since 2002 (Exhibit 1).</p>",
        "<p><b>Origins.</b> Dick and Mac McDonald opened their restaurant in San Bernardino, California, in 1940, with a menu cut to burgers, fries and "
        "drinks so that they could focus on quality and speed. Ray Kroc joined them in 1954; together they founded the "
        "McDonald's Corporation in 1955 to franchise the formula across the country, and in 1961 Kroc bought the brothers out and opened Hamburger "
        "University. He described the business as a stool with three legs: the corporation, the franchisees and the suppliers. Franchisees ran their "
        "own restaurants inside a shared system and were free to innovate (the Big Mac and the Egg McMuffin were theirs) as long as they kept four "
        "principles: quality, service, cleanliness and value. The volume of the system made suppliers willing to meet its standards.</p>",
        "<p><b>Growth.</b> The chain went abroad in 1967 (Canada) and 1971 (Japan and Europe), added the Big Mac (1968), breakfast (1977), the Happy Meal "
        "(1979) and drive-throughs (1975), and passed 7,500 restaurants by Kroc's death in 1984. Between 1991 and 1998 the number of countries almost "
        "doubled to 114, with adaptations such as kosher menus in Israel, halal menus in Arab countries and lamb patties in India.</p>",
        "<p><b>The Plan to Win.</b> After four chief executives in two years, Jim Skinner launched in 2004 the “Plan to Win”. The company had been opening a restaurant somewhere in the world every 4.5 hours; it "
        "now cut US openings to 50 to 100 a year and sold more in the existing ones: longer hours, more than $1 billion of "
        "remodelling, and a test process for new products that produced the McCafé coffee range. Don Thompson, an engineer who had led McCafé, became "
        "chief executive in 2012 when the easy gains had been taken. He added products such as the McWrap, cut slow sellers and gave US regions more "
        "autonomy, but customers still found the menu confusing, doubted the ingredients, waited too long and criticised how workers were treated.</p>",
        "<p>Easterbrook had turned around the UK and European business and come back in 2013 to lead corporate "
        "strategy. Some doubted that another insider could shake the company up; others valued his experience in branding and his focus on the menu. "
        "He called himself an “internal activist” and promised a “modern, progressive burger company”.</p>",
        "<h4>2. A market on the move</h4>",
        "<p>The US quick-service market was forecast to grow 22%, from about $183 billion to $224 billion in 2017 (Exhibit 3). Several trends, "
        "however, pointed to trouble for a company built on hamburgers.</p>",
        "<p><b>Economy.</b> Unemployment had halved from its 2009 peak of 10.0% to 5.1% in 2015, and real disposable income per head was near record "
        "levels. More people ate out, and in April 2015 Americans spent more in restaurants than in grocery stores for the first time, but customers "
        "with more money trade up to better food. The rise came from millennials, who treat eating out as a social activity and will pay more.</p>",
        "<p><b>Health.</b> Obesity cost the world an estimated $2 trillion a year and US health care $663 billion. Beef was still 58% of the meat Americans ate, but the health-conscious were moving to poultry. Since 2010, chains with 20 or more "
        "outlets had to show calories on their menus. Under pressure over antibiotics in farming, McDonald's, which claimed to be the country's largest restaurant "
        "seller of chicken, promised to stop buying chicken raised with antibiotics important to human medicine.</p>",
        "<p><b>Supply costs.</b> A drought in Texas pushed beef prices up from late 2012; in January 2014 the US herd was 87.7 million head, the "
        "lowest since 1951, and herds take years to rebuild. Grain, fuel and eggs had also become dearer. Healthier menus cost more while customers stayed price-sensitive, squeezing already tight margins.</p>",
        "<p><b>Customers.</b> The average American ate out five times a week, and McDonald's served 11 to 12% of those meals. In a typical restaurant breakfast brought 30% of sales, lunch 24%, and the afternoon, dinner and late night 15 to 16% each. An average restaurant sold about $1.7 million a year for "
        "an operating profit of about $150,000. The target segments were mothers, children and young adults. With 17% of US young people obese, "
        "McDonald's cut the calories of the Happy Meal by 20% and sodium by 15%. But McDonald's was not among the ten favourite restaurants of 18 to 32 year olds, who preferred chains that were open "
        "about their sourcing, such as Chipotle and Panera Bread. McDonald's had instead been hurt by revelations about beef tallow in its fries and "
        "treated beef trimmings in its burgers.</p>",
        "<h4>3. Rivals on every front</h4>",
        "<p>McDonald's was about twice the size of its nearest global rival, the three Yum! Brands chains together, and held almost half of the US "
        "hamburger market, more than three times Wendy's or Burger King. Yet all of them outperformed it on the stock market in 2015.</p>",
        "<p><b>Burger King</b> merged with Tim Hortons in 2014 to form Restaurant Brands International, with $23 billion in sales, more than 18,000 "
        "restaurants in about 100 countries and a lower Canadian tax rate. It relied on simplicity: new products made from the "
        "same ingredients, limited-time offers and aggressive promotions that did not slow service. <b>Wendy's</b>, with more than 6,500 "
        "restaurants in 28 countries, sold fresh food made to order, paired cheap value burgers with premium sandwiches and remodelled its "
        "restaurants at up to $700,000 each, after which they sold 5 to 25% more. <b>Taco Bell</b>, with about 6,000 US restaurants, launched eight "
        "to ten products a year; breakfast already brought 7% of sales and orders through its app were 20% larger than at the counter.</p>",
        "<p><b>Subway</b>, with 44,000 restaurants and a fresher, healthier image, saw its sales fall for the first time in 2014, by 3.3% to $11.9 "
        "billion. <b>Fast-casual</b> chains, with better food, no table service and prices "
        "that were low enough, grew 10.5% in 2014 against 6.1% for traditional fast food, and premium burger chains such as Five Guys and Shake Shack "
        "grew ten times faster than fast food from 2008 to 2013. McDonald's dropped its own premium Angus burgers in 2013 after four years: few would "
        "pay $4 to $5 next to the Dollar Menu. Finally, McCafé had brought McDonald's into <b>coffee</b>, against Starbucks and Dunkin' Donuts, which were adding food "
        "and breakfasts.</p>",
        T([
            ["Size", "14,300 US restaurants; almost half of the US hamburger market",
             "18,000+ restaurants in about 100 countries (with Tim Hortons); $23bn sales", "6,500+ restaurants in 28 countries",
             "About 6,000 US restaurants, 80% franchised", "44,000 restaurants, 27,000 in the US; $11.9bn sales"],
            ["How it competes", "Speed, price and convenience; a menu of more than 120 items", "Simple menu from shared ingredients, promotions",
             "Fresh, made to order; value items plus premium items", "Constant new products, breakfast, app", "Healthy, fresh sandwiches"],
            ["Recent trend", "Net income down almost 15% in 2014", "Shares ahead of McDonald's; lower tax after merger",
             "Remodelled stores sell 5 to 25% more", "Plans to double revenue in ten years", "First ever sales fall, minus 3.3% in 2014"],
            ["Customer satisfaction 2015 (ACSI)", "67", "72", "73", "72", "77"],
        ], ["", "McDonald's", "Burger King", "Wendy's", "Taco Bell", "Subway"]),
        "<h4>4. What broke</h4>",
        "<p><b>Menu and speed.</b> The menu had grown to 121 items in 2014, from 33 in 1990, yet five products (Big Mac, hamburger, cheeseburger, "
        "McNuggets and fries) still made 30% of sales. Complexity slowed every order: the average drive-through time was 189.49 seconds, almost a "
        "minute slower than Wendy's. Easterbrook's first big move was all-day breakfast in all 14,300 US restaurants, due in the autumn of 2015: kitchens "
        "needed separate grills and toasters at $500 to $5,000 each, and an internal estimate put the gain at 2.5% of sales a year. Franchisees also got "
        "more freedom to pick local items from the company's product pipeline. Against the premium chains, the company was testing “Build Your Own” "
        "burgers ordered on tablets: $1.50 dearer than a Big Mac, 7 to 8 minutes to prepare and about $100,000 of investment per restaurant, in a "
        "chain that took two-thirds of its revenue at the drive-through.</p>",
        "<p><b>Quality and image.</b> After years of bad press, a consumer magazine ranked the Big Mac last of 21 US burgers in 2014, and in 2015 "
        "McDonald's came last in the American Customer Satisfaction Index, with 67 points, down 6% (Exhibit 2). Easterbrook made food quality a "
        "priority: chicken without key antibiotics, dairy without growth hormones, fewer preservatives. US fries still had 19 ingredients, against "
        "five in the United Kingdom.</p>",
        "<p><b>Millennials and digital.</b> From 2011 to 2014, visits by 19 to 21 year olds to fast-casual restaurants rose 2.3% while their visits to "
        "McDonald's fell 12.9% (Exhibit 3). They chose fresh and healthy over fast and convenient. Easterbrook's answer was digital: a former Google "
        "executive would lead an “Experience of the Future” programme with social media, a smartphone app and mobile payment.</p>",
        "<p><b>Labour.</b> One customer complaint in five concerned rude staff, and McDonald's ranked next to last in friendliness; staff turnover in fast food reached 60% a year. The company raised pay to at least $1 above the local minimum "
        "wage and added paid holidays, but only for the 90,000 employees of its own restaurants, leaving franchisees under pressure to match it. "
        "Activists demanded $15 an hour, and the labour regulator's general counsel argued that McDonald's should be treated as joint employer of "
        "its franchisees' staff.</p>",
        "<p><b>Abroad.</b> Almost 70% of revenue came from outside the United States. A strong dollar now made the products dearer for foreign "
        "customers; Asian sales were still recovering from a 2014 scandal over a Chinese supplier accused of selling expired meat; and in Russia "
        "several restaurants were closed after failed inspections, seen as retaliation for US sanctions. The UK and European business, by contrast, "
        "was among the strongest in the group.</p>",
        "<h4>5. The decision</h4>",
        "<p>Easterbrook had promised stronger financial discipline, faster decisions and clear accountability, but those were means, not a strategy. "
        "McDonald's faced the worst identity crisis in its history: trying to be everything to everyone, it had lost ground on every front. Fast-casual "
        "chains won on taste and image, and catching them seemed to mean giving up speed, one of McDonald's core strengths. Millennials would pay "
        "more for better food, but the company could not lose its value-seeking customers. Variety attracted people, but complexity raised costs and "
        "slowed service. Franchisees worried about pay rises they would have to match, and investors watched shares that had risen 5% since 2013 "
        "against 36% for the market.</p>",
        "<p>Before all-day breakfast reaches the restaurants this autumn, Easterbrook has to give the board and the franchisees a clear view on three "
        "questions:</p>",
        "<ol><li>Which trends in the external environment will have the greatest impact on McDonald's ability to keep its competitive advantage, "
        "and which are threats and which opportunities.</li>"
        "<li>How McDonald's is positioned against its main competitors, from Burger King and Wendy's to fast-casual and coffee chains, and which "
        "position it should defend.</li>"
        "<li>Which international strategy McDonald's follows, in a business that earns almost 70% of its revenue abroad, whether it is effective, and "
        "what should be standardised and what adapted country by country.</li></ol>",
        "<p>The 2.5% that all-day breakfast might add will not be enough on its own. Without a clear strategic identity, every new initiative risks "
        "becoming one more item on a menu that is already too long.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. McDonald's financial data, 2010 to 2014 ($ millions, except per-share data)", html=T([
            ["Sales", "24,075", "27,006", "27,567", "28,106", "27,441"],
            ["Cost of goods sold", "13,237", "14,990", "15,349", "15,704", "15,446"],
            ["Selling, general and administrative expenses", "2,333", "2,394", "2,455", "2,386", "2,488"],
            ["Income taxes", "2,054", "2,509", "2,614", "2,619", "2,614"],
            ["Net income", "4,946", "5,503", "5,465", "5,586", "4,758"],
            ["Earnings per share, diluted ($)", "4.58", "5.27", "5.36", "5.55", "4.82"],
            ["Total assets", "31,975", "32,990", "35,387", "36,626", "34,281"],
            ["Long-term debt", "11,497", "12,134", "13,633", "14,130", "14,990"],
            ["Shareholders' equity", "14,634", "14,390", "15,294", "16,010", "12,853"],
        ], ["", "2010", "2011", "2012", "2013", "2014"], num=(1, 2, 3, 4, 5)) +
            "<p>Share price, January 2013 to 1 September 2015: McDonald's up 4.96%, S&amp;P 500 index up 36.22%. Total shareholder return: "
            "34.7% in 2011 (first of the 30 Dow Jones stocks), minus 10.75% in 2012 (last).</p>"),
        dict(title="Exhibit 2. Customer satisfaction with limited-service restaurants (ACSI score out of 100)", html=T([
            ["Limited-service restaurants, average", "80", "77", "-3.8%"],
            ["Chick-fil-A", "n.m.", "86", "n.a."],
            ["Chipotle Mexican Grill", "n.m.", "83", "n.a."],
            ["Dunkin' Donuts", "75", "78", "+4%"],
            ["Subway", "78", "77", "-1%"],
            ["Wendy's", "78", "73", "-6%"],
            ["KFC", "74", "73", "-1%"],
            ["Burger King", "76", "72", "-5%"],
            ["Taco Bell", "72", "72", "0%"],
            ["McDonald's", "71", "67", "-6%"],
        ], ["Chain", "2014", "2015", "Change"], num=(1, 2, 3)) + "<p>n.m.: not measured in 2014.</p>"),
        dict(title="Exhibit 3. The market, the menu and the average restaurant", html=T([
            ["US quick-service market", "About $183bn; forecast $224bn in 2017 (range $217bn to $230bn)"],
            ["Sales growth in 2014", "Fast casual 10.5%; traditional fast food 6.1%"],
            ["Items on the McDonald's menu", "9 in 1948; 33 in 1990; 121 in 2014"],
            ["Average drive-through time, McDonald's", "189.49 seconds, almost a minute slower than Wendy's"],
            ["Average restaurant", "Sales about $1.7m a year; operating profit about $150,000"],
            ["All-day breakfast", "$500 to $5,000 per kitchen; internal estimate of plus 2.5% sales a year"],
            ["“Build Your Own” burgers", "About $100,000 per restaurant; $1.50 dearer than a Big Mac; 7 to 8 minutes"],
            ["Change in monthly visits, 2011 to 2014, age 19 to 21", "Fast casual plus 2.3%; McDonald's minus 12.9%"],
            ["Change in monthly visits, 2011 to 2014, age 22 to 37", "Fast casual plus 5.2%; McDonald's flat"],
        ], ["Item", "Figure"])),
    ],
    questions=[
        dict(pts=3.5, topic="PESTEL: the trends that matter",
             stem="Which trends in McDonald's external environment will have the greatest impact on its ability to maintain its competitive advantage?",
             answer="<h4>Structure</h4><p>Name the advantage first (scale, speed, price, a standard system run with franchisees and suppliers, a famous "
                    "brand), then a PESTEL limited to the factors that touch it, each with its direction (opportunity or threat), its impact and the "
                    "case's evidence. Finish with the two or three that matter most.</p>"
                    "<h4>Calculations, step by step</h4>" + WORK(
                        STEP("Market growth", "The US quick-service market (Exhibit 3, $bn).",
                             calc=["Growth to 2017: 224 ÷ 183 = 1.22"],
                             r="The market grows 22%: demand is not the problem, McDonald's share of it is."),
                        STEP("Profit fall", "Net income in 2013 and 2014 (Exhibit 1, $m).",
                             calc=["Change in 2014: (4,758 − 5,586) ÷ 5,586 = −14.8%"]),
                        STEP("All-day breakfast per restaurant", "Average sales of $1.7m, the internal estimate of 2.5% more sales and "
                             "the average operating profit (Exhibit 3).",
                             calc=["Margin: 150,000 ÷ 1,700,000 = 8.8%",
                                   "Extra sales: 1,700,000 × 2.5% = 42,500",
                                   "Extra profit at that margin: 42,500 × 8.8% = 3,740"],
                             r="A retrofit of $500 to $5,000 pays back in under a year and a half even at the top of the range: a cheap answer "
                               "to one trend, not a strategy.")) +
                    "<h4>Analysis</h4><ul>"
                    "<li><b>Sociocultural (threat, high)</b>: health concerns (obesity costs $2 trillion a year worldwide; 17% of US young people are "
                    "obese; a shift from beef, 58% of US meat, to poultry) and millennials who want fresh, transparent, socially aware food. Their "
                    "visits to McDonald's fell 12.9% (age 19 to 21) while fast-casual visits rose, and McDonald's is not in their top ten. It attacks "
                    "the brand and the core menu, which still brings 30% of sales from five items.</li>"
                    "<li><b>Economic (mixed, high)</b>: unemployment down from 10.0% to 5.1% and record income mean more meals out (opportunity), but "
                    "customers trade up to fast casual, whose sales grew 10.5% against 6.1% (threat). Beef, grain and egg costs squeeze a margin of "
                    "about 8.8% in the average restaurant. Abroad, a strong dollar makes products dearer where almost 70% of revenue is earned.</li>"
                    "<li><b>Technological (opportunity, medium to high)</b>: ordering apps, mobile payment and delivery. Taco Bell's app raises the "
                    "average order by 20%; McDonald's scale can fund its own “Experience of the Future”, but it starts behind.</li>"
                    "<li><b>Legal and political (threat, medium)</b>: calorie labelling for chains of 20 or more outlets, pressure on antibiotics, the "
                    "$15 minimum wage campaign and the joint-employer claim, which would make McDonald's liable for conditions in franchised "
                    "restaurants; abroad, political risk such as the closures in Russia.</li>"
                    "<li><b>Ecological (threat, medium)</b>: the Texas drought cut the US herd to 87.7 million head, the lowest since 1951, and herds "
                    "take years to rebuild, so beef stays dear.</li></ul>"
                    "<p class=\"reco\">Conclusion: the trends with the greatest impact are the <b>sociocultural</b> shift to fresh, healthy, transparent "
                    "food, led by millennials, and the <b>economic</b> trade-up to fast casual combined with rising input costs; both hit the core of "
                    "the advantage (a cheap, fast, standard menu). Technology is the main opportunity. McDonald's must improve food quality and "
                    "trust without losing speed and price, and own its digital relationship with customers.</p>"),
        dict(pts=3, topic="Competitive position",
             stem="How is McDonald's positioned vis-à-vis its main competitors?",
             answer="<h4>Structure</h4><p>Group the rivals into strategic groups, place McDonald's on price and perceived quality with the case's "
                    "figures, judge its generic strategy, and close with the pressure from the five forces.</p>"
                    "<h4>Calculations, step by step</h4>" + WORK(
                        STEP("Satisfaction gap", "ACSI scores, 2015 (Exhibit 2).",
                             calc=["Against the average: 67 − 77 = −10",
                                   "Against Wendy's: 67 − 73 = −6",
                                   "Against Chick-fil-A: 67 − 86 = −19"]),
                        STEP("Cost of the premium test", "“Build Your Own” investment against the average restaurant's operating profit "
                             "(Exhibit 3).",
                             calc=["Years of profit: 100,000 ÷ 150,000 = 0.67"],
                             r="Eight months of a restaurant's profit for a product sold only inside, while two-thirds of revenue comes "
                               "from the drive-through.")) +
                    "<h4>Analysis</h4><ul>"
                    "<li><b>Strategic groups</b>: traditional burger chains (Burger King, Wendy's); other quick-service chains (Taco Bell, Subway, KFC); "
                    "fast casual and premium burgers (Chipotle, Panera, Five Guys, Shake Shack), with higher prices and perceived quality; coffee chains "
                    "(Starbucks, Dunkin' Donuts), which compete for breakfast.</li>"
                    "<li><b>Position</b>: the leader by size (twice its nearest global rival, almost half the US hamburger market, more than three times "
                    "Wendy's or Burger King) and a <b>cost leader</b> on scale, price and convenience. But it is drifting into the middle: last in "
                    "satisfaction (67), almost a minute slower than Wendy's, and its premium attempts (Angus, “Build Your Own”) clash with the Dollar "
                    "Menu and with speed. Burger King wins on simplicity, Wendy's on fresh food and a two-tier menu, Taco Bell on innovation and "
                    "digital, fast casual on quality and image. Subway shows that a healthy image alone is not enough: its sales fell 3.3% in 2014.</li>"
                    "<li><b>Five forces</b>: rivalry high (promotions, rivals' shares ahead in 2015); substitutes high (fast casual growing 10.5%, coffee "
                    "shops selling food, eating at home); buyers individually weak but price-sensitive with no switching costs; suppliers weak against "
                    "its volume, but input prices rise; entry into fast casual is easy, entry at McDonald's scale is not.</li></ul>"
                    "<p class=\"reco\">Conclusion: strong on scale, cost and reach, weak on perceived quality, service and image. McDonald's should "
                    "defend cost leadership with parity on quality (a shorter menu that restores speed, better ingredients, friendlier service) rather "
                    "than chase the premium segment, where fast casual is stronger.</p>"),
        dict(pts=3.5, topic="International strategy",
             stem="What international strategy does McDonald's employ? Is it effective? How?",
             answer="<h4>Structure</h4><p>Place McDonald's in the internationalisation matrix with evidence on each axis, then judge its effectiveness "
                    "with results and limits from the case.</p>"
                    "<h4>Calculations, step by step</h4>" + WORK(
                        STEP("Revenue earned abroad", "Sales in 2014 (Exhibit 1, $m) and the share from outside the United States (almost 70%).",
                             calc=["Revenue abroad: 27,441 × 70% = 19,209"],
                             r="About $19bn a year depends on how well the system travels.")) +
                    "<h4>The two pressures</h4><ul>"
                    "<li><b>Cost pressure: high.</b> A price-driven, low-margin business (about 8.8% in the average restaurant) where scale in purchasing, "
                    "standard processes, Hamburger University and a supplier network built on the system's volume keep costs down.</li>"
                    "<li><b>Local adaptation: medium.</b> The core products and the four principles (quality, service, cleanliness, value) are the same "
                    "everywhere, but menus change where culture demands it: kosher in Israel, halal in Arab countries, lamb patties in India; even the "
                    "fries differ (five ingredients in the United Kingdom, 19 in the United States). Local franchisees and suppliers run the system in "
                    "each country.</li></ul>"
                    "<p>So McDonald's follows a <b>transnational</b> strategy: a global platform (brand, operating system, core menu, the three-legged "
                    "stool of company, franchisees and suppliers) with local adaptation at the edges, and ideas that travel, as franchisee inventions "
                    "such as the Big Mac did and as the local items chosen from a global product pipeline now do. It is not global standardisation, because menus and recipes do change by country, nor multidomestic, because each country does not reinvent the brand, the system or the core menu.</p>"
                    "<h4>Effectiveness</h4><ul>"
                    "<li><b>Yes</b>: from Canada in 1967 to 114 countries by 1998, growing through local franchisees; almost 70% of revenue now comes from "
                    "abroad; the UK and European business, turned around by Easterbrook, is among the best performers.</li>"
                    "<li><b>Limits</b>: exposure to currency (a strong dollar makes products dearer abroad), to supplier failures (the 2014 expired-meat "
                    "scandal in China) and to politics (closures in Russia); and a standard platform makes the whole system slow to respond to the "
                    "health trend.</li></ul>"
                    "<p class=\"reco\">Verdict: effective, because it standardises what creates scale and adapts only what customers notice. To keep it "
                    "working, tighten control of local supply chains, manage currency risk and spread ideas faster between countries, such as the "
                    "simpler UK recipes.</p>"),
    ],
)


CASES = [MCD]
