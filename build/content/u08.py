"""Unit 8: competing through technology, sustainability and talent (modules 6, 7 and 8: Netflix, Ikea, Glovo)."""
from svg import Svg
import bilingual.u08 as B

N = 8
TITLE = "Competing through technology, sustainability and talent"
SHORT = "Technology, ESG, talent"

INTRO = [
    'Unit 8 adds three levers to the strategies of Units 6 and 7: technology (Netflix), sustainability (Ikea) and talent (Glovo). Each lowers cost, raises willingness to pay or opens growth, and the exam wants the number.',
    'Tools: MIT CISR digital business models, platform and subscription economics, ESG and the materiality matrix, circular economy and carbon, the HR cycle, appraisal and pay.',
    'In the exam: place the company on the grid, name the material topics and their targets, and align hiring, appraisal and pay with the strategy.',
]

KEYWORDS = [
    ("Digital business model (DBM)", "MIT CISR grid that crosses knowledge of the end customer with business design (value chain or ecosystem): supplier, omnichannel, modular producer, ecosystem driver."),
    ("Platform and ecosystem", "a platform matches two or more groups and grows with network effects; the ecosystem is the coordinated network of firms, devices and customers around it."),
    ("ESG", "environmental, social and governance criteria that investors and regulators use to judge a company beyond its financial results."),
    ("SDGs", "the UN's 17 Sustainable Development Goals, adopted in 2015 for 2030; a company picks the few it contributes to most."),
    ("Materiality", "the sustainability topics that matter both to the business and to its stakeholders; they go into strategy, targets and the report."),
    ("Circular economy", "keeping products and materials in use through reuse, repair, remanufacturing and recycling instead of take, make and dispose."),
    ("From hire to retire", "the whole employee cycle: planning, recruitment, selection, orientation, training, appraisal, pay, career and exit."),
    ("Performance appraisal", "judging how people perform against standards of behaviour or results, to train, pay and promote them."),
]

SM_BIG = dict(
    title="Three levers, one test",
    sm=[
        "<b>Technology</b>: place the company on the DBM grid (customer knowledge × business design), name its digital advantage and the move it should make.",
        "<b>Platforms and subscriptions</b>: show the network effect and compute the unit economics: contribution per order, LTV / CAC.",
        "<b>Sustainability</b>: build the materiality matrix with case topics and turn the top three into targets; count emissions by scope.",
        "<b>Talent</b>: walk the HR cycle and check that the five HR decisions fit the strategy; fix what the bonus rewards.",
        "Close every answer with the link to advantage: lower cost, higher willingness to pay or new growth.",
    ],
    rule="A lever counts only if it moves cost, willingness to pay or growth: say which, with a number.",
)



# ------------------------------------------------------------------ 8.1 DBM
def mini_dbm():
    s = Svg(200, 110, "Small two-by-two grid with Netflix moving from the value-chain column to the ecosystem column in the top row.")
    x0, y0, cw, ch, g, gx = 30, 6, 72, 40, 3, 22
    names = [["Omnichannel", "Eco. driver"], ["Supplier", "Modular"]]
    for r in range(2):
        for c in range(2):
            x, y = x0 + c * (cw + gx), y0 + r * (ch + g)
            s.rect(x, y, cw, ch, fill="grey", stroke="line", rx=4)
            s.text(x + 4, y + 12, names[r][c], size=9, color="muted", anchor="start")
    s.circle(92, 32, 4.5, tone="solid_orange")
    s.circle(134, 32, 4.5, tone="solid_green")
    # the move crosses the gap between the two columns and stops 1 px short of the right cell
    s.arrow(x0 + cw + 1, 32, x0 + cw + gx - 1, 32, color="orange", sw=1.4)
    s.text(85, 35.5, "Netflix '99", size=9, color="orange", bold=True, anchor="end")
    s.text(141, 35.5, "today", size=9, color="green", bold=True, anchor="start")
    s.vtext(16, 49, "customer data", size=9, color="muted", bold=False)
    s.text(115, 104, "value chain → ecosystem", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 8.2 platforms
def mini_platform():
    s = Svg(200, 110, "A hub with three sides and a circular network-effect arrow.")
    nodes = [(46, 30, "customers", 0, -10), (154, 30, "shops", 0, -10), (100, 96, "couriers", 9, 3.5)]
    for x, y, t, dx, dy in nodes:
        s.line(x, y, 100, 52, color="blue", sw=1.3)
    s.circle(100, 52, 17, tone="solid_blue", text="App", size=9.5, bold=True)
    for x, y, t, dx, dy in nodes:
        s.circle(x, y, 5.5, tone="blue")
        s.text(x + dx, y + dy, t, size=9.5, anchor="start" if dx else "middle")
    s.path("M129.5,57.2 A30,30 0 0 1 107.8,81", color="green", dash="3 2", head="end", sw=1.4)
    s.text(140, 78, "network", size=9, color="green", anchor="start", bold=True)
    s.text(140, 89, "effect", size=9, color="green", anchor="start", bold=True)
    return s.render()


# ------------------------------------------------------------------ 8.3 ESG and materiality
def mini_esg():
    s = Svg(200, 110, "The 17 SDGs as small squares, with goals 7, 12 and 13 highlighted as the ones a heat-pump maker moves most.")
    hi = {7: "7", 12: "12", 13: "13"}
    for k in range(17):
        r, c = divmod(k, 6)
        x, y = 22 + c * 27, 8 + r * 27
        n = k + 1
        if n in hi:
            s.rect(x, y, 23, 23, fill="#1f7a4d", stroke="#1f7a4d", rx=3)
            s.text(x + 11.5, y + 15.5, hi[n], size=10, color="#ffffff", bold=True)
        else:
            s.rect(x, y, 23, 23, fill="grey", stroke="line", rx=3)
            s.text(x + 11.5, y + 15.5, str(n), size=9, color="muted")
    s.text(100, 103, "17 SDGs: pick the few you move", size=9.5, color="fg", bold=True)
    return s.render()


# ------------------------------------------------------------------ 8.4 circular economy and carbon
def mini_circular():
    s = Svg(200, 110, "Left: a straight take-make-dispose arrow ending in a cross. Right: a closed loop arrow.")
    s.arrow(10, 40, 80, 40, color="muted", sw=1.8)
    s.line(84, 34, 94, 46, color="red", sw=2)
    s.line(94, 34, 84, 46, color="red", sw=2)
    s.text(50, 62, "linear", size=9.5, color="muted", bold=True)
    s.text(50, 76, "take, make, dispose", size=9, color="muted")
    s.path("M150,18 A24,24 0 1 1 127,40", color="green", sw=2.4, head="end")
    s.text(150, 46, "R", size=12, color="green", bold=True)
    s.text(150, 84, "circular", size=9.5, color="green", bold=True)
    s.text(150, 97, "reuse, repair, recycle", size=9, color="green")
    return s.render()


# ------------------------------------------------------------------ 8.5 HR cycle
def mini_hr():
    s = Svg(200, 110, "A circular cycle with four stops: hire, develop, retain, retire.")
    cx, cy, r = 100, 55, 34
    s.path("M%s,%s A%s,%s 0 1 1 %s,%s" % (cx, cy - r, r, r, cx - 1, cy - r), color="blue", sw=1.8)
    pts = [(cx, cy - r, "hire", 0, -6), (cx + r, cy, "develop", 8, 4), (cx, cy + r, "retain", 0, 16), (cx - r, cy, "retire", -8, 4)]
    for x, y, t, dx, dy in pts:
        s.circle(x, y, 5, tone="solid_blue")
        s.text(x + dx, y + dy, t, size=9.5, anchor="start" if dx > 0 else ("end" if dx < 0 else "middle"), bold=True)
    s.text(cx, cy + 4, "strategy", size=9, color="muted")
    return s.render()


# ------------------------------------------------------------------ 8.6 appraisal and pay
def mini_perf():
    s = Svg(200, 110, "Stacked pay-mix bar: fixed salary, variable pay, benefits and emotional salary.")
    segs = [("fixed", 80, "#2f5bd3"), ("variable", 40, "#1f7a4d"), ("benefits", 32, "#6b3fb3"), ("emotional", 28, "#b8460f")]
    x = 10
    mids = []
    for t, w, c in segs:
        s.rect(x, 26, w, 28, fill=c, stroke="#ffffff", rx=3, sw=1.5, opacity=0.9)
        mids.append(x + w / 2)
        x += w
    s.text(mids[0], 20, "fixed", size=9, color="muted")
    s.text(mids[2], 20, "benefits", size=9, color="muted")
    s.text(mids[1], 66, "variable", size=9, color="muted")
    s.text(190, 66, "emotional", size=9, color="muted", anchor="end")
    s.text(100, 88, "goal → appraisal → pay", size=10, color="fg", bold=True)
    s.text(100, 103, "you get what you pay for", size=9.5, color="orange", italic=True)
    return s.render()


# ------------------------------------------------------------------ chapters
CHAPTERS = [
    dict(
        title="The DBM grid: four digital business models",
        lead="Two questions place any company on the MIT CISR grid: how well does it know the end customer, and does it run a value chain or an ecosystem?",
        mini=mini_dbm(),
        gl="Know the end customer? Run a chain or orchestrate an ecosystem? Four models; drivers earn most, suppliers least.",
        steps=[dict(
            id="u8-dbm",
            title="Supplier, omnichannel, modular producer, ecosystem driver",
            kp="The digital business model framework of MIT CISR (Weill and Woerner) asks two questions about any company: how much "
               "does it know about its <b>end customer</b>, and does it run its own <b>value chain</b> or orchestrate an <b>ecosystem</b> of "
               "partners? Crossing the answers gives four models, supplier, omnichannel, modular producer and ecosystem driver, each winning with a "
               "different digital advantage. In MIT's surveys ecosystem drivers lead in revenue growth and margin and suppliers trail, which is why "
               "the framework is used to say where a company stands and where it should move.",
            fig=B.fig_dbm_frame("en"),
            ft="The framework: customer knowledge × business design",
            side=["Up means more knowledge of the end customer, right an ecosystem instead of an own chain; the arrows around the grid are the "
                  "usual moves between models."],
            cap="The MIT CISR grid: four models, the digital advantage each relies on and the moves between them, drawn without companies: the "
                "case places Netflix and its partners on it.",
            pts=[
                ("Two axes", "The vertical axis measures knowledge of the end customer: a company that sells through agents, retailers or installers "
                 "knows only part of who buys, what they use and why, while one that owns the relationship sees all of it. The horizontal axis is "
                 "business design, read through control: in a value chain the company sets brand, price, contracts and data for its own products; in "
                 "an ecosystem it opens its offer to third parties, even rivals, and takes a rent on each match. Both axes must be argued with "
                 "evidence from the case, because a firm can look digital without having moved on either."),
                ("Supplier", "The supplier sells through someone else's channel and competes on product and cost; its digital advantage is "
                 "<b>content</b>, the product itself. As channels go digital, the intermediary owns the customer data and compares suppliers side by "
                 "side, so price pressure grows and the industry consolidates: this is the model where power is lost. It still works for a firm whose "
                 "product is so good that every channel must carry it, which links it to differentiation and to the buyer power of the "
                 "channel."),
                ("Omnichannel", "The omnichannel firm owns the relationship with the end customer across physical and digital channels while still "
                 "running its own value chain. Its advantage is <b>customer experience</b>: it knows the customer's history and needs and bundles "
                 "products around them instead of selling them in silos. It fails when the channels stay separate, so the customer is a stranger in "
                 "each, or when it pushes only its own products while customers want choice, which is the opening an ecosystem exploits."),
                ("Modular producer", "The modular producer makes a plug-and-play product or service that any ecosystem can connect through APIs, "
                 "without owning the end customer. Its advantage is the <b>platform</b>: processes, data and infrastructure good and cheap enough to be "
                 "chosen again and again. The market is hyper-competitive and only the best three or four of each category earn money, so it is a "
                 "game of scale and cost, and most of the customer data stays with the partner that plugs it in."),
                ("Ecosystem driver", "The ecosystem driver is the destination for a whole domain of customer needs: it owns the relationship, adds "
                 "partners' and even rivals' offers, and collects a rent on each interaction plus the data from all of them. It needs all three "
                 "advantages at once, content, experience and platform, and the governance to keep partners on board. MIT finds it the most "
                 "profitable model, but each domain has room for only one or two, so it is a destination to earn, not a default recommendation."),
                ("Moving between models", "The arrows are the usual paths. A supplier goes direct to capture the relationship and the data (towards "
                 "omnichannel) or exposes its product through APIs (towards modular producer); an omnichannel firm becomes a driver by opening its "
                 "platform to third parties; a modular producer adds the customer relationship. Every move has a cost and a risk, typically a conflict "
                 "with the channel that sells today, so it must be justified with a number: the margin recovered, the revenue added or the data "
                 "gained."),
            ],
            how=["In a case, place the company with evidence on both axes (who knows the customer, who controls brand, price, contracts and data), "
                 "name the digital advantage it relies on and the risk of staying put, and propose one move with a number and its main risk. Do not "
                 "jump to “become an ecosystem driver” unless the company already has the content, the experience and the platform to get there."],
            case=dict(name="Netflix", ctx=[
                "Netflix was founded in 1997 and launched a DVD-by-mail subscription in 1999: members paid a monthly fee, and the company, not a "
                "video store, owned the relationship and the rental history. It added streaming in 2007 and its own series with House of Cards in "
                "2013, and in January 2016 it went live in 130 more countries at once. It built its own content-delivery network (Open Connect) and "
                "runs most of its systems on Amazon Web Services, while telecom operators such as Movistar in Spain bundle it into their fibre and "
                "TV packages. When studios such as Disney took their catalogues back to launch their own services, Netflix leaned on its own "
                "productions; it added a cheaper plan with ads in 2022, began charging for password sharing in 2023 and ended 2024 with more than "
                "300 million paid memberships. The case turns on how a mail-order subscription became the ecosystem driver of video entertainment, "
                "and what each partner around it is. The insurer of the calculation slide is fictional."]),
            figs=[
                dict(t="Moving between models: what going direct is worth (worked example 1)", fig=B.calc_brisamar("en"),
                     cap="A fictional insurer that sells through agents weighs an app: the move from supplier towards omnichannel, with numbers.",
                     side=["The saving pays only if the agents stay on side: a move towards omnichannel always meets the channel that sells today."]),
                dict(case=True, t="Two axes: only Netflix sees every viewer and sets the partners' rules", fig=B.ex_dbm_market("en"),
                     cap="The video market around Netflix as a network: how much of the viewer each player sees, and who plugs into whom.",
                     side=["Studios and AWS never see the viewer and operators see only their bill: one quadrant each. Netflix sees every view and "
                           "hosts the others: top right."]),
                dict(case=True, t="Moving between models: Netflix went from DVD by mail to ecosystem driver", fig=B.ex_netflix_path("en"),
                     cap="Netflix's path on a timeline: each step added a digital advantage and more partners around the service.",
                     side=["DVD by mail already owned the customer, so Netflix started as omnichannel, not supplier; streaming and its own series "
                           "added the platform and the content."]),
                dict(case=True, t="Ecosystem driver: Netflix needs content, experience and platform at once", fig=B.ex_netflix_adv("en"),
                     cap="The three digital advantages with Netflix's evidence, and the model each one would give on its own.",
                     side=["Any one column alone would make Netflix a supplier, an omnichannel firm or a modular producer; the three together, with "
                           "partners, make the driver."]),
            ],
            trap="Being online does not make a company an ecosystem driver: a retailer that sells only its own products in its own app is still a "
                 "value chain (omnichannel). The test is whether third parties, even rivals, reach customers through it while it collects a rent.",
            sm=["Two axes: knowledge of the end customer × business design (value chain or ecosystem); four models, each with one digital advantage.",
                "Answer = quadrant with evidence + advantage + one move with a number. Netflix = ecosystem driver, reached step by step."],
            rule="Place it on both axes with evidence, then name the move and its number.",
        )],
    ),
    dict(
        title="Platforms, ecosystems, D2C and subscription",
        lead="Digital models earn money in new ways: matching sides of a market, selling direct and charging every month. Each has its own arithmetic.",
        mini=mini_platform(),
        gl="Platforms grow by network effects; D2C swaps a retailer's margin for data and logistics; subscriptions live on churn.",
        steps=[dict(
            id="u8-platforms",
            title="How platforms, D2C and subscriptions make money",
            kp="Digital business models earn money in three ways that traditional firms do not. A <b>platform</b> matches two or more "
               "groups, customers and sellers or providers, and takes a commission on each match; <b>direct-to-consumer</b> (D2C) sells without the "
               "retailer and keeps its margin in exchange for logistics, acquisition costs and the customer data; a <b>subscription</b> "
               "charges every month and lives or dies by how long customers stay. Each model has its own arithmetic, and the exam "
               "expects it in numbers.",
            fig=B.fig_plat_frame("en"),
            ft="The framework: pipeline or platform, and the contribution per order",
            side=["A pipeline buys or makes and resells; a platform only matches sides, so its test is a contribution per order that density and "
                  "scale must turn positive."],
            cap="Pipeline against platform, the cross-side network effect and the contribution of one order, schematic: the case puts Glovo's "
                "numbers on it.",
            fig2=B.fig_plat_frame2("en"),
            ft2="The framework: the D2C margin and subscription LTV",
            side2=["Going direct swaps the retailer's margin for fulfilment and acquisition costs; a subscription is worth its monthly margin "
                   "divided by churn."],
            cap2="Selling through a retailer against selling direct, and the subscription chain from fee to LTV, without figures.",
            pts=[
                ("Pipeline or platform", "A pipeline creates value in a line: it buys or makes a product, owns the stock and resells it at a margin, "
                 "so it grows by adding capacity. A platform owns little of what changes hands; it provides the matching, payments, data and rules "
                 "that let independent sides trade, and earns a commission (take rate) on each match. That is why it can grow faster than any "
                 "pipeline, and why its risks differ: the sides can leave or use rival platforms at the same time, and regulators may ask who is "
                 "responsible for the people working through it."),
                ("Network effects", "In a platform each side attracts the other: more customers draw more sellers, and more sellers draw more "
                 "customers. This cross-side network effect creates the chicken-and-egg problem, because at the start neither side has a reason to "
                 "join, so platforms subsidise one side with low prices or promotions until the loop runs on its own. Once it runs it is a barrier to "
                 "entry and the market tends towards one or two winners. The effect is only as wide as the network that matters: if the value "
                 "comes from local density, each city is a separate battle."),
                ("Platform unit economics", "The test of a platform is the contribution per order: commission and fees minus what is paid to the "
                 "providers, promotions and payment costs. Fixed costs, technology, marketing and the local teams, are then covered by volume, so "
                 "break-even orders = fixed costs ÷ contribution. Density links the two: more orders per provider hour and per square "
                 "kilometre lower the cost of each order, while promotions bought to grow volume can make every extra order lose money."),
                ("D2C", "Selling direct to the consumer removes the retailer and its margin, often the largest slice of the final price, but the "
                 "brand then pays fulfilment, payments and the cost of acquiring each customer (CAC), which the retailer used to carry. The prize is "
                 "the relationship and the data, what customers buy, use and abandon, which feeds pricing and new products. D2C pays when acquisition "
                 "stays cheap and there is enough scale to dilute the fixed costs; at small scale a licence or a retailer is often worth more."),
                ("Subscription", "A subscription turns a sale into a stream: the monthly fee × the gross margin gives the monthly margin, and dividing "
                 "it by monthly churn gives the lifetime value (LTV), because the average life is 1 ÷ churn. The model is healthy when LTV is at "
                 "least three times the cost of acquiring the subscriber and the payback, CAC ÷ monthly margin, is short. Churn is the lever "
                 "with most effect: halving it doubles LTV, which is why subscription firms spend on retention, plan tiers and switching costs "
                 "before they spend on acquisition."),
            ],
            how=["In a case, first say which model the company uses (pipeline, platform, D2C or subscription; many mix them), then compute its key "
                 "number: contribution per order and break-even for a platform, the margin kept and the CAC for D2C, LTV ÷ CAC and payback for a "
                 "subscription. Close with the lever that moves that number most."],
            case=dict(name="Netflix and Glovo", ctx=[
                "Glovo, founded in Barcelona in 2015, is a delivery platform: customers order food, groceries and other products from partner "
                "restaurants and shops, and couriers bring them. It earns a commission from partners and a delivery fee from customers, competes "
                "with Uber Eats and Just Eat city by city, and has been majority-owned by the German group Delivery Hero since 2022. Netflix "
                "is the subscription side: a monthly fee per member, a cheaper plan with ads since 2022 and a charge for paid sharing since "
                "2023, while studios that used to license their catalogues to it, such as Disney with Disney+, now also sell direct. The case asks "
                "how each model makes money: Glovo's order economics and network effects, and the arithmetic of a subscription or a direct service. "
                "All euro figures in the slides are illustrative; the Glovo order uses the numbers of worked example 3."]),
            figs=[
                dict(case=True, t="Network effects: in each Glovo city partners and orders feed each other", fig=B.ex_glovo_loop("en"),
                     cap="The two loops of one Glovo city: cross-side (partners and customers) and density (orders per courier hour).",
                     side=["Because the loop is local, Glovo wins or loses city by city: a strong network in Madrid adds nothing in a new city."]),
                dict(case=True, t="Platform unit economics: at €3.60 an order Glovo needs 250,000 orders", fig=B.ex_glovo_order("en"),
                     cap="One order's contribution with its drivers, and the break-even of one large city at four contributions (illustrative; "
                         "worked example 3 uses the same figures).",
                     side=["One euro more per order, from density or fewer promotions, cuts break-even by 54,000 orders a month; one euro more "
                           "of promotions adds 96,000."]),
                dict(case=True, t="D2C: going direct beats a Netflix licence only above 2.5m subscribers", fig=B.ex_studio_d2c("en"),
                     cap="A studio's catalogue licensed to Netflix or sold direct (illustrative €m a year).",
                     side=["At 2.5 million subscribers going direct only matches the licence; what tips the choice is the viewer data and the "
                           "relationship, the logic behind Disney+."]),
                dict(case=True, t="Subscription: halving Netflix's churn doubles what each member is worth", fig=B.ex_netflix_ltv("en"),
                     cap="LTV of one Netflix member at three monthly churn rates, against CAC (illustrative €).",
                     side=["At 4% churn a member is worth 2× CAC, at 2% 4×; the ad plan and paid sharing work on the same formula, keeping members "
                           "and adding revenue."]),
            ],
            trap="A platform does not own what it sells: if the company buys stock and resells it, it is a pipeline with an app. And volume is not "
                 "profit: orders bought with promotions can have a negative contribution.",
            sm=["Platform: contribution per order × density; break-even = fixed costs ÷ contribution; network effects leave one or two winners.",
                "D2C keeps the retailer's margin but pays CAC and logistics; subscription LTV = monthly margin ÷ churn, test LTV ÷ CAC ≥ 3."],
            rule="Platforms: contribution per order × density. Subscriptions: LTV ÷ CAC, driven by churn.",
        )],
    ),
    dict(
        title="ESG, the SDGs and the materiality matrix",
        lead="Sustainability enters strategy through a short list of material topics, not through a list of good intentions.",
        mini=mini_esg(),
        gl="ESG is how investors judge you; the SDGs say where you contribute; materiality picks the few topics that matter.",
        steps=[dict(
            id="u8-esg",
            title="From ESG and the SDGs to the topics that matter",
            kp="Sustainability enters strategy through three lenses. <b>ESG</b> (environmental, social and governance) is how investors, lenders "
               "and regulators judge a company beyond its accounts; the UN's 17 <b>Sustainable Development Goals</b> (SDGs), set in 2015 for 2030, "
               "say where it can contribute; and the <b>materiality matrix</b> selects the few topics that matter both to "
               "stakeholders and to the business. Only the material topics become targets with an indicator, an owner and a budget, which is what "
               "separates a strategy from a list of good intentions.",
            fig=B.fig_esg_frame("en"),
            ft="The framework: materiality matrix, ESG pillars and the SDGs",
            side=["Topics high on both axes are material and get a target, an indicator and an owner; the pillars say where to look for topics "
                  "and the SDGs which goals they serve."],
            cap="The materiality matrix with its four zones, the three ESG pillars and the chain from a material topic to a target, without "
                "companies: the case fills it with Ikea's topics.",
            pts=[
                ("The three ESG pillars", "ESG groups the questions that outside investors ask: <b>environmental</b> (climate, pollution and waste, "
                 "water, scarce resources), <b>social</b> (human rights, working conditions in the company and at its suppliers, product safety, "
                 "equality, data) and <b>governance</b> (an independent board, executive pay, honest accounts, ethics and anti-corruption). Ratings "
                 "and reporting rules such as the EU's push companies to report on all three, so ESG is first a language of risk and of access to "
                 "capital. It does not say which topics matter most to a given company: that is the job of materiality."),
                ("The SDGs", "The 17 SDGs are the UN's goals for 2030, from poverty and health to climate, oceans and responsible consumption. They "
                 "are written for countries, so a company does not adopt all seventeen: it picks the two or three that its business really moves, "
                 "through its products, its operations or its supply chain, and shows its contribution with indicators. Ticking many goals with no "
                 "measurable link to the business is a sign of greenwashing rather than of strategy."),
                ("The materiality matrix", "The matrix scores each topic on its importance to stakeholders (customers, employees, investors, "
                 "regulators, communities) and on its impact on the business (revenue, cost, risk, capital). Topics above the threshold on both axes "
                 "are <b>material</b> and enter the strategy; those that matter to stakeholders but less to the business are managed and reported; "
                 "those that hit the business but worry few stakeholders are handled as ordinary costs or risks; the rest are monitored. Scores come "
                 "from surveys, interviews and data, and the matrix must be refreshed, because a new law or a scandal can move a topic across the line."),
                ("From topics to targets", "A material topic only counts once it becomes a target with a date, an indicator (KPI) that can be "
                 "measured, an owner and a budget: the same SMART logic as any business goal. Targets are best set on the whole value "
                 "chain, not only on the company's own sites, and linked to the SDG they serve. A matrix whose material corner has no targets, or "
                 "targets with no indicator, is the most common form of greenwashing in practice."),
                ("Why it creates value", "Sustainability creates value when it moves a branch of the profit tree: higher revenue from "
                 "products customers prefer or that cut their own costs, lower cost from using less energy and material, lower risk from a secure "
                 "supply or fewer fines and scandals, and a cheaper cost of capital from lenders and investors who reward good ESG ratings. If no "
                 "branch moves, it is a cost the company must justify on other grounds, which is why the exam asks for the number."),
            ],
            how=["In a case, list the candidate topics under E, S and G, score them on both axes with a reason for each score and draw the matrix. "
                 "Then turn the two or three material topics into targets with a KPI, a date and an owner, name the SDG each serves, and say which "
                 "branch of the profit tree it moves."],
            case=dict(name="Ikea", ctx=[
                "Ikea was founded in Sweden in 1943 and sells low-price, flat-pack furniture that customers carry home and assemble themselves. Its "
                "scale makes its sustainability topics large: it is one of the world's biggest users of wood, it buys from suppliers in many "
                "countries, and most of its climate footprint comes from the materials it buys and from the energy its products use in customers' "
                "homes, not from its stores. Its strategy, People & Planet Positive, commits it to be climate positive by 2030, to use only "
                "renewable or recycled materials by 2030 and to source its wood from more sustainable sources, FSC-certified or recycled; its "
                "suppliers must follow a code of conduct called IWAY. Product safety is a topic too: in 2016 it recalled millions of chests of "
                "drawers, the Malm among them, in North America after tip-over accidents. The case asks which of these topics are material and how "
                "they become targets and value. The scores in the matrix and the euro figures are illustrative."]),
            figs=[
                dict(case=True, t="The materiality matrix: four of Ikea's nine topics clear 3.5 on both axes", fig=B.ex_ikea_matrix("en"),
                     cap="Ikea's topics with their two scores, grouped by the zone of the matrix they fall in (illustrative scores; the topics "
                         "come from the case).",
                     side=["Working conditions at suppliers matter greatly to stakeholders but sit below the business threshold: they are managed and "
                           "reported through IWAY, not ignored."]),
                dict(case=True, t="From topics to targets: three of Ikea's four material topics have a goal", fig=B.ex_ikea_targets("en"),
                     cap="Ikea's material topics turned into goals with an indicator and the SDG they serve; the red row is the gap.",
                     side=["Three topics have dated public goals; product safety, material since the 2016 recall, still needs a target with an owner "
                           "and a date."]),
                dict(case=True, t="Why it creates value: Ikea's moves reach revenue, cost, risk and capital", fig=B.ex_ikea_value("en"),
                     cap="The value levers of Ikea's sustainability as a tree (the green bond saving is illustrative).",
                     side=["Flat packs were designed to cut cost and also cut emissions: the strongest ESG moves are the ones that pay in the profit "
                           "tree as well."]),
            ],
            trap="A matrix where every topic is material, or whose material topics have no target, KPI or owner, is greenwashing. And ESG is not "
                 "charity: each material topic must move revenue, cost, risk or the cost of capital.",
            sm=["ESG = E, S and G pillars; SDGs: pick the two or three the business moves; material = high for stakeholders and for the business.",
                "Material topic → target, KPI, owner, budget → value in the profit tree. Ikea: climate, wood, circular products, safety."],
            rule="Material = matters to stakeholders and to the business; every material topic needs a target.",
        )],
    ),
    dict(
        title="Circular economy and the road to carbon neutral",
        lead="Two practical questions: how long can we keep products and materials in use, and how many tonnes of CO2 do we emit, cut and offset?",
        mini=mini_circular(),
        gl="Tighter loops keep more value; carbon neutral = emissions by scope, minus cuts, minus offsets for the rest.",
        steps=[dict(
            id="u8-circular",
            title="Closing the loop and counting the carbon",
            kp="The <b>circular economy</b> replaces the linear chain of take, make, use and dispose with loops that keep "
               "products and materials in use, and the <b>R-ladder</b> ranks those loops from refusing and reducing material down to recycling and "
               "energy recovery. Carbon is counted with the same value-chain logic: emissions by <b>scope</b>, cut first where they are "
               "largest, and offsets only for what cannot be cut. Together they turn the two big environmental topics of most companies into "
               "numbers a strategy can target.",
            fig=B.fig_circ_frame("en"),
            ft="The framework: the linear chain and the loops of the R-ladder",
            side=["The tighter the loop, the more of the product's value is kept: reuse and repair keep the product, recycling only its material, "
                  "recovery only its energy."],
            cap="The linear economy with the circular loops of the R-ladder and how circularity is measured, schematic: the case places Ikea's moves "
                "on it.",
            fig2=B.fig_carbon_frame("en"),
            ft2="The framework: emissions by scope, cut first, offset last",
            side2=["Scope 3 sits outside the company and is usually the largest; carbon neutral may offset a large residual, net zero needs about "
                   "90% cut first."],
            cap2="The three scopes along the value chain and the path from baseline to net, without figures.",
            pts=[
                ("From linear to circular", "The linear economy takes raw materials, makes a product, uses it and throws it away, so value is lost "
                 "at every disposal and the company's costs follow raw material prices. The circular economy designs products and business models so "
                 "that products, parts and materials go round again: products last longer, are shared, repaired or resold, and materials return to "
                 "production. It changes the business model, not only the factory: selling use instead of ownership, buying back used products or "
                 "selling spare parts are strategic choices with their own revenue and cost."),
                ("The R-ladder", "The ladder ranks the options by how much value they keep. At the top is design: refuse (R0) what is not needed, "
                 "rethink (R1) how the product is used, reduce (R2) material and energy. Then come the loops that extend the life of the product: "
                 "reuse (R3), repair (R4), refurbish (R5), remanufacture (R6) and repurpose (R7). At the bottom are the loops that keep only the "
                 "material or its energy: recycle (R8) and recover (R9). The rule is to climb as high as the business allows, because recycling, "
                 "where most companies start, is the loosest loop."),
                ("Measuring it", "Circularity is measured per unit of service, not per product. MIPS (material input per unit of service) divides all "
                 "the material used over a product's life by the service it gives, such as years of use or kilometres, so a longer or a second life "
                 "lowers it even if the product weighs more. Life-cycle assessment (LCA) adds the environmental impacts of every stage, from "
                 "extraction to disposal, and shows where the largest impact sits, which is where the next loop should be closed."),
                ("Carbon by scope", "The GHG Protocol splits emissions into three scopes. Scope 1 is what the company burns itself, fuel in its "
                 "boilers and vehicles; scope 2 the electricity and heat it buys; scope 3 everything else in its value chain, upstream in purchased "
                 "materials and transport and downstream in the use and end of life of its products. For most companies scope 3 is by far the "
                 "largest, so a plan that covers only its own sites misses most of the problem, and the levers sit in purchasing, product design and "
                 "suppliers."),
                ("Carbon neutral or net zero", "A company can call itself carbon neutral when it offsets whatever it still emits, however large the "
                 "residual, which is why the claim is weak. Net-zero standards ask for cuts first, about 90% across all scopes, and allow removals "
                 "only for the small residual. The order is fixed: measure by scope, cut where the tonnes are, then offset or remove the rest; offsets "
                 "bought instead of cuts are a cost with no lasting advantage and a risk to reputation."),
            ],
            how=["In a case, place each of the company's circular moves on the R-ladder and say which rung it should climb next; compute a MIPS or a "
                 "cost per unit of service if there are numbers. For carbon, split the emissions by scope, show which scope dominates, and build the "
                 "plan cutting first with the largest levers, with offsets last."],
            case=dict(name="Ikea", ctx=[
                "Ikea has made the circular economy part of its business model. Its flat-pack furniture uses less material and ships "
                "densely, it sells spare parts so that furniture lasts longer, and since around 2020 it has run a buy-back service in many countries "
                "that takes used Ikea furniture from customers and resells it in its stores. Some of its kitchen fronts are made from recycled PET "
                "bottles. Its goals for 2030 are to use only renewable or recycled materials and to be climate positive, reducing more greenhouse "
                "gas across its value chain than that chain emits. Most of those emissions sit outside its own stores and trucks, in the materials "
                "it buys, its suppliers' factories and the energy its products use in customers' homes, which is why it moved its whole lighting "
                "range to LED and invests in wind and solar power. The case asks where Ikea stands on the R-ladder and where its carbon really is. "
                "The bookcase kilograms and the split of the footprint in the slides are illustrative."]),
            figs=[
                dict(case=True, t="The R-ladder: Ikea's moves sit on four rungs, from R2 to R8", fig=B.ex_ikea_ladder("en"),
                     cap="Ikea's circular moves on the R-ladder: design at the top, longer life in the middle, materials at the bottom.",
                     side=["Buy-back and spare parts keep the whole product in use, worth more than recycling its material; refurbish and "
                           "remanufacture are the rungs still to climb."]),
                dict(case=True, t="Measuring it: a second life through buy-back cuts a bookcase's MIPS by 48%", fig=B.ex_ikea_mips("en"),
                     cap="MIPS of one bookcase with one life and with a second life (illustrative kilograms and years).",
                     side=["The second life adds 1 kg of parts and 10 years of use: material per year of service falls by almost half, and Ikea sells "
                           "the same piece twice."]),
                dict(case=True, t="Carbon by scope: 95 of every 100 tonnes of Ikea's footprint are scope 3", fig=B.ex_ikea_carbon("en"),
                     cap="Ikea's footprint as 100 squares by scope, the pale ones cut by its main levers (illustrative split).",
                     side=["Renewable power in stores and electric deliveries cut only 4 points; materials, suppliers' energy and products in use carry "
                           "the plan, and 60 is still far from net zero."]),
            ],
            trap="Recycling is not the best circular option: it is the loosest loop and keeps the least value. And “carbon neutral” bought mostly "
                 "with offsets, with scope 3 left uncounted, is not a climate strategy.",
            sm=["R-ladder: design (refuse, rethink, reduce) → longer life (reuse to repurpose) → recycle, recover; MIPS per unit of service.",
                "Scopes 1, 2 and 3; scope 3 is usually the largest; cut first (net zero ≈ 90%), offset last. Ikea's carbon sits mostly in scope 3."],
            rule="Cut by scope before you offset; keep products in use before you recycle.",
        )],
    ),
    dict(
        title="From hire to retire: the HR cycle",
        lead="Talent becomes an advantage only if hiring, training, appraisal and pay work as one system that serves the strategy.",
        mini=mini_hr(),
        gl="Plan, recruit or decruit, select, orient, train, appraise, pay, develop; five HR decisions must fit the strategy.",
        steps=[dict(
            id="u8-hr-cycle",
            title="The HR cycle and the five strategic HR decisions",
            kp="Talent becomes a source of advantage only when the whole <b>HR cycle</b>, from hire to retire, works as one "
               "system that serves the strategy: planning how many people and which skills are needed, recruiting or cutting, selecting, "
               "developing, appraising, paying and retaining them until they leave. Above the cycle sit <b>five strategic HR decisions</b>, on "
               "selection, appraisal, incentives, management development and labour relations, which must fit the strategy and each other.",
            fig=B.fig_hr_frame("en"),
            ft="The framework: the HR cycle and the five strategic decisions",
            side=["The cycle follows each employee from planning to exit, inside a labour market and labour law; the five decisions on the right set "
                  "the policy for every stage."],
            cap="The HR cycle in three bands, attract and select, develop and retain, with the exit and the five strategic HR decisions, without "
                "companies: the case applies it to Glovo's couriers.",
            fig2=B.fig_sel_frame("en"),
            ft2="The framework: the four outcomes of a selection decision",
            side2=["Two of the four outcomes are errors; a valid and reliable method shrinks both, and the hit rate and the talent missed measure "
                   "how well it works."],
            cap2="The selection decision as a two-by-two and the measures built on it, without figures.",
            pts=[
                ("The cycle follows the employee", "The cycle has three bands. <b>Attract and select</b> turns the strategy into a plan of jobs "
                 "(job analysis, description and person specification), recruits candidates or cuts staff, and selects among them. <b>Develop</b> "
                 "brings people into the job through orientation, training and management development. <b>Retain</b> appraises performance, pays "
                 "and rewards, and offers a career, until the exit, through resignation, retirement or dismissal, starts the planning again. All of "
                 "it happens inside an external environment of labour markets, labour law, unions and technology that the company does not control."),
                ("Planning: recruit or decruit", "Planning compares the people the strategy needs with those the company has. A shortage is met by "
                 "recruitment, internal or external, through job sites, referrals, campuses or headhunters; a surplus by decruitment, from attrition "
                 "and early retirement to dismissals. Decruitment is costly and visible: in Spain an unfair dismissal costs 33 days of salary per year "
                 "worked and a fair objective one 20, so plans built on attrition and early retirement are cheaper but slower, and the best people "
                 "tend to leave first."),
                ("Selection: valid and reliable", "Selection screens the pool that recruitment built. Each decision has four outcomes: two correct "
                 "ones, hiring someone who succeeds and rejecting someone who would fail, and two errors, accepting someone who fails and rejecting "
                 "someone who would have succeeded. A method is <b>valid</b> if its results predict performance in the job and <b>reliable</b> if it "
                 "gives the same result every time; work samples and structured interviews are usually the most valid. The hit rate (good hires ÷ "
                 "all hires) measures the method, and the funnel yield says how many candidates to attract for each hire."),
                ("Develop and retain", "Orientation introduces new people to the job and the company; training builds skills on and off the job "
                 "(rotation, mentoring, e-learning); management development prepares future managers formally or informally. Retention depends on "
                 "appraisal, pay and career working together. Turnover is a cost, recruitment, training and lost productivity, so a company "
                 "whose strategy depends on experienced people must invest more in this band than one that can replace them easily."),
                ("Five strategic decisions", "The cycle is run by five policy choices: <b>selection and promotion</b> (make talent inside or buy it "
                 "outside), <b>appraisal</b> (judge the process or the results), <b>incentives</b> (pay the position or the performance), "
                 "<b>management development</b> (build skills or spot them) and <b>labour relations</b> (how the company deals with unions and "
                 "employee participation). There is no single right answer: the choices must fit the competitive strategy, a cost leader "
                 "standardising jobs, a differentiator investing in scarce skills, and they must be consistent with each other."),
            ],
            how=["In a case, walk the cycle stage by stage with the case facts, then state the five strategic decisions as the company takes them "
                 "and test each against the strategy. If there are numbers, compute the cost of the people decision, severance against attrition or "
                 "the cost per unit of a new contract, and say which option fits."],
            case=dict(name="Glovo", ctx=[
                "Glovo built its delivery network with couriers who worked as self-employed contractors: they signed up in the app, chose "
                "their hours and were paid per order. The model was challenged in court and then in law. In September 2020 Spain's Supreme Court "
                "ruled that a Glovo courier was an employee, not self-employed, and the 2021 Rider Law presumed an employment relationship for "
                "couriers working through delivery platforms and required platforms to inform workers' representatives about the algorithms that "
                "shape working conditions. In 2024 Glovo announced that it would move its couriers in Spain to employment contracts. The case asks "
                "how the change of contract alters every stage of the HR cycle and each strategic decision, and what it costs. The plant of the "
                "calculation slide is fictional and the euro figures are illustrative."]),
            figs=[
                dict(t="Planning: cutting 60 jobs by dismissal or by attrition (worked example 6)", fig=B.calc_cut("en"),
                     cap="Severance against a soft plan for a fictional plant, with the numbers of worked example 6.",
                     side=["Decruitment through attrition and early retirement costs a tenth of unfair dismissals, but takes 18 months and needs "
                           "retention bonuses for key people."]),
                dict(case=True, t="The cycle follows the employee: contracts change every stage at Glovo", fig=B.ex_glovo_cycle("en"),
                     cap="Glovo's HR cycle for couriers, with self-employed and with employed couriers.",
                     side=["With self-employed couriers most of the cycle ran through the app; employment brings planning, training duties, pay per "
                           "hour and dismissal rules."]),
                dict(case=True, t="Five strategic decisions: Glovo stops buying capacity and manages people", fig=B.ex_glovo_decisions("en"),
                     cap="The five strategic HR decisions at Glovo before and after the change of contract.",
                     side=["The decisions shift together: planned shifts need team leads, pay per hour needs appraisal by supervisors, and employees "
                           "bring collective bargaining."]),
                dict(case=True, t="Labour relations: an employed courier needs 1.95 orders an hour to match €5",
                     fig=B.ex_glovo_cost("en"),
                     cap="Cost per order of an employed courier against the €5 paid per order before (illustrative euros).",
                     side=["A fixed cost per hour makes density the key number: below 1.95 orders an hour each order costs more than before, above "
                           "it less."]),
            ],
            trap="Recruitment is not selection: recruitment builds the pool, selection screens it. And talent policy is strategy, not "
                 "administration: the five decisions must change when the strategy or the law changes, as Glovo's did.",
            sm=["Cycle: plan → recruit or decruit → select → orient, train, develop → appraise, pay, retain → exit; five decisions fit the strategy.",
                "Selection: valid and reliable methods cut both errors. Glovo: employment turns bought capacity into managed people."],
            rule="Decide make or buy first; then point every HR practice at the same strategy.",
        )],
    ),
    dict(
        title="Performance appraisal and pay",
        lead="What you measure and pay for is what you get: the appraisal method and the bonus formula are strategy in disguise.",
        mini=mini_perf(),
        gl="Seven appraisal methods, SMART or FAST goals, a pay mix; at Glovo, scoring couriers by algorithm judged results narrowly.",
        steps=[dict(
            id="u8-performance",
            title="Appraisal methods, goals and incentive design",
            kp="<b>Performance appraisal</b> judges how people perform against standards of behaviour or results, so "
               "that the company can train, pay and promote them; <b>pay</b> then turns that judgement into money and other rewards. "
               "The method, the goals and the weights of the bonus decide what people actually do, which makes them strategy in disguise: what you "
               "measure and pay for is what you get.",
            fig=B.fig_perf_frame("en"),
            ft="The framework: seven appraisal methods, SMART and FAST goals",
            side=["Methods further right cost more time; higher up they give more specific, comparable evidence. SMART checks each goal, FAST keeps "
                  "goals alive during the year."],
            cap="Seven appraisal methods by cost and by how specific their evidence is, and the two checklists for goals, without companies: the "
                "case places Glovo's jobs on it.",
            fig2=B.fig_pay_frame("en"),
            ft2="The framework: the pay mix and the incentive chain",
            side2=["Each part of the pay mix rewards something different; the bonus follows a chain from goal to pay, and one vague link makes it "
                   "impossible to calculate."],
            cap2="The pay mix and the chain from goal to bonus with its formula, without figures.",
            pts=[
                ("Appraisal: what is judged", "An appraisal can judge an overall impression, behaviours or results. The <b>written essay</b> and "
                 "the <b>graphic rating scale</b> are cheap but vague; <b>multiperson comparison</b> ranks people against each other and carries legal "
                 "and morale risks; the <b>critical incident</b> method records real examples of good and bad behaviour; <b>BARS</b> "
                 "(behaviourally anchored rating scales) anchor each point of the scale in a real behaviour of the job; <b>MBO</b> (management by "
                 "objectives, APO) judges results against goals agreed in advance; and <b>360°</b> feedback gathers the views of the boss, peers, "
                 "reports and clients. The more specific the evidence, the more time the method costs."),
                ("Matching the method to the job", "The right method depends on what the job controls. When the person controls measurable "
                 "results, MBO judges what matters; when results depend on others or arrive late, behaviour-based methods such as BARS judge what the "
                 "person can influence; for managers whose work is seen from many sides, 360° adds the views a boss alone misses. One method for "
                 "everyone is cheaper, but it judges some jobs on things they do not control, which feels unfair and drives the wrong behaviour."),
                ("Goals: SMART and FAST", "Goals link the appraisal to the strategy. <b>SMART</b> checks how each goal is written: specific, "
                 "measurable, achievable, realistic and time-bound. <b>FAST</b> (frequently discussed, ambitious, specific, transparent) adds how "
                 "goals are used during the year: reviewed often rather than once, stretching rather than safe, and visible so that teams can align. "
                 "A goal that fails either test cannot be appraised fairly, and so cannot be paid fairly."),
                ("The pay mix", "Total pay mixes several parts, each rewarding something different: <b>fixed salary</b> pays the job, skills, market "
                 "and tenure; <b>variable pay</b> rewards this year's results; <b>shares</b> tie people to long-term value; <b>benefits</b> such as "
                 "health insurance, meals or transport add tax and retention value; and <b>emotional salary</b>, flexibility, training and climate, "
                 "rewards without money. The mix follows the strategy: more variable pay where results are measurable and individual, more fixed and "
                 "long-term pay where cooperation and patience matter."),
                ("Incentive design", "A bonus follows a chain, goal, appraisal of attainment, weight, points earned and pay, so bonus = target bonus × "
                 "Σ (weight × attainment). People optimise what is weighted, so the weights must sit on the drivers of the strategy, few enough to "
                 "matter, with floors and caps that limit gaming. A bonus on volume alone buys volume, often with discounts or promotions; one on "
                 "short-term profit alone cuts investment. Balanced weights pay less for the wrong growth and more for the right one."),
            ],
            how=["In a case, match an appraisal method to each key job with a reason, rewrite one goal so that it passes SMART and FAST, and compute "
                 "the bonus from the target, the weights and the attainment. Then show what the current scheme rewards and move the weights onto the "
                 "drivers of the strategy."],
            case=dict(name="Glovo", ctx=[
                "With self-employed couriers, Glovo appraised and rewarded through its app: an excellence score built from customer and "
                "partner ratings, work in the busiest hours and reliability decided which couriers could book the next time slots first, and pay "
                "came per order. When Spain's Supreme Court ruled in 2020 that a courier was an employee, this kind of scoring was part of the "
                "evidence that the platform directed the work, and the 2021 Rider Law required platforms to share with workers' representatives the "
                "rules of the algorithms that affect working conditions. With employed couriers and a large staff of city managers, support agents "
                "and engineers, Glovo needs appraisal methods and incentives for very different jobs. The case asks how to appraise each job and "
                "what a city manager's bonus should reward. The goals, weights and euro figures in the slides are illustrative."]),
            figs=[
                dict(case=True, t="Appraisal: Glovo's score was cheap and specific but judged availability",
                     fig=B.ex_glovo_score("en"),
                     cap="How Glovo's courier score worked, and how it fares against the tests of a good appraisal.",
                     side=["An algorithm made the score cheap and specific; its flaw was what it measured, availability as much as service, and "
                           "that couriers could not check the rules."]),
                dict(case=True, t="Matching the method to the job: three Glovo jobs, three methods",
                     fig=B.ex_glovo_match("en"),
                     cap="Three Glovo jobs and the method that fits what each controls (illustrative).",
                     side=["The city manager controls measurable results, the support agent the behaviour in each chat, and the team lead is seen by "
                           "many people: three jobs, three methods."]),
                dict(case=True, t="Goals: one FAST goal turns into €3,000 of a city manager's bonus", fig=B.ex_glovo_goal("en"),
                     cap="One goal of a Glovo city manager checked against SMART and FAST, and what each result pays (illustrative).",
                     side=["Halfway from 1.8 to 2.2 orders per courier hour is 50% attainment; with a 30% weight it earns 15% of the €20,000 target "
                           "bonus."]),
                dict(case=True, t="Incentive design: 80% on orders pays 108% for bought growth, balanced 57%",
                     fig=B.ex_glovo_bonus("en"),
                     cap="A city manager's bonus under an old scheme weighted on orders and under a balanced one (illustrative attainment and euros).",
                     side=["Orders grew 10% thanks to promotions while contribution per order did not: the balanced scheme pays for productivity and "
                           "service, not bought volume."]),
            ],
            trap="Do not pay only for what is easy to count: a bonus on volume alone buys volume with discounts and promotions, and one on "
                 "short-term profit alone cuts investment. And an algorithm that rates people is still an appraisal: its criteria must be valid "
                 "and known.",
            sm=["Seven methods from essay to 360°: more specific evidence costs more time; match the method to what the job controls; SMART and FAST goals.",
                "Bonus = target × Σ (weight × attainment); weights on the strategy's drivers. Glovo: 80% on orders paid for bought volume."],
            rule="You get what you pay for: weight the bonus on the drivers of the strategy.",
        )],
    ),
]

EXS = [
    ("Brisamar Seguros (fictional) sells home insurance only through 300 independent agents: 400,000 policies at an average premium of €320, "
     "with a 15% agent commission. The board wants an app where customers manage their policy and report claims. Which digital business model "
     "is it in, where would the app move it and what is at stake?",
     "<p><b>Today: supplier</b> (partial knowledge of the end customer, value chain run through agents), like the insurers selling through "
     "independent agents in the course.</p><p><b>The app moves it towards omnichannel</b>: it would own the relationship and the claims data. "
     "Premiums = 400,000 × €320 = €128m; commissions = 15% = €19.2m. If 25% of renewals move to the app at a 5% service cost, the saving is "
     "(15% − 5%) × 25% × €128m = <b>€3.2m a year</b>.</p><p><b>Risk:</b> channel conflict with the agents who sell 100% today. Keep them for "
     "advice and new sales, and pay them a smaller commission on online renewals so they do not fight the app.</p>"),
    ("A fictional meal-kit subscription charges €60 a month with a 35% gross margin, loses 10% of its subscribers every month and spends €90 to "
     "win each new one. Is the model healthy? What churn, or what CAC, would give LTV / CAC = 3?",
     "<p>LTV = 60 × 35% / 10% = 21 / 0.10 = <b>€210</b>; LTV / CAC = 210 / 90 = <b>2.3</b>, below 3: each new subscriber barely pays back.</p>"
     "<p>For a ratio of 3 with CAC €90, LTV must be €270, so churn = 21 / 270 = <b>7.8%</b>. Or, with churn unchanged, CAC must fall to "
     "210 / 3 = <b>€70</b>.</p><p>Retention is the cheaper lever: skip-a-week options and menu variety attack churn directly.</p>"),
    ("A fictional grocery-delivery app has an average basket of €40, takes a 20% commission and a €2.90 delivery fee, pays couriers €5 per "
     "order, spends €1.50 per order on promotions and pays 2% of the basket in card fees. What is the contribution per order and how many "
     "orders a month cover €900k of fixed costs?",
     "<p>Contribution = 40 × 20% + 2.90 − 5 − 1.50 − 40 × 2% = 8 + 2.90 − 5 − 1.50 − 0.80 = <b>€3.60</b> per order.</p>"
     "<p>Break-even = 900,000 / 3.60 = <b>250,000 orders a month</b>, about 8,300 a day. The levers are density (more orders per courier hour "
     "lowers the €5) and fewer promotions once the network effect holds the customers.</p>"),
    ("A fictional food company scores its topics (stakeholders, business) from 1 to 5: packaging waste (4.5, 4.2), water use on farms (3.8, 4.4), "
     "salt and sugar (4.6, 3.2), farmers' income (4.0, 2.9), plant energy (3.0, 3.8), board diversity (2.8, 2.0). With a 3.5 threshold on both "
     "axes, which topics are material and what should it do?",
     "<p><b>Material</b> (both ≥ 3.5): packaging waste and water use on farms. Each needs a target and an indicator, e.g. 100% recyclable "
     "packaging by 2028 (% of tonnes) and −20% litres per kg of product by 2030.</p><p><b>Stakeholder concerns</b> (stakeholders high, business "
     "lower): salt and sugar and farmers' income: manage and report; salt and sugar is close to the line and could become material with sugar "
     "taxes. <b>Business risk</b>: plant energy (3.8 business): manage it as a cost. <b>Monitor</b>: board diversity.</p>"),
    ("A fictional manufacturer emits 20 kt CO2e in scope 1, 30 kt in scope 2 and 150 kt in scope 3. Its 2030 targets are −50% on scopes 1 and 2 "
     "and −30% on scope 3. How many tonnes must it cut, what share of the total is scope 3, and what would it cost to call itself carbon neutral "
     "by buying offsets at an assumed €15 per tonne after the cuts?",
     "<p>Cuts: scopes 1 + 2 = 50 kt × 50% = 25 kt; scope 3 = 150 × 30% = 45 kt; total <b>70 kt</b> of 200 kt = 35%.</p>"
     "<p>Scope 3 is 150 / 200 = <b>75%</b> of the total: the plan depends on suppliers and on the use of its products, not on its own plants.</p>"
     "<p>Residual = 130 kt × €15 = <b>€1.95m a year</b> of offsets: expensive and weak, because net-zero standards expect about 90% cuts first.</p>"),
    ("A fictional plant with 600 employees must lose 60 jobs within 18 months. Natural attrition is 6% a year, the average salary is €30,000 and "
     "average seniority 10 years. Compare unfair dismissals now with a plan based on attrition and early retirement.",
     "<p>Unfair dismissal: 30,000 / 365 × 33 × 10 = €27.1k per person; 60 people = <b>€1.63m</b> (fair objective dismissal: 20 days, "
     "€16.4k each, €0.99m).</p><p>Attrition: 600 × 6% × 1.5 years = <b>54 leavers</b> in 18 months; the other 6 can come from early retirement "
     "or voluntary exits, about 6 × €27k = €0.16m.</p><p>The soft plan is ten times cheaper and protects the climate, but slower, and the people "
     "who leave voluntarily are often the best: add retention bonuses for key roles.</p>"),
]


# The visible claim of each step (the first paragraph is replaced by it); the rest of the text sits behind the folds.
LEADS = {
    'u8-dbm': 'MIT CISR crosses two questions, how much the firm knows about its end customer and whether it runs its own chain or orchestrates an ecosystem. The four models are supplier, omnichannel, modular producer and ecosystem driver; ecosystem drivers lead in growth and margin.',
    'u8-platforms': 'A platform matches groups and takes a commission; D2C sells without the retailer and keeps its margin for the cost of logistics, acquisition and customer data; a subscription charges monthly and depends on how long customers stay. Each has its own arithmetic.',
    'u8-esg': 'ESG is how investors and regulators judge a company beyond its accounts; the 17 UN SDGs (2015, for 2030) show where it can contribute; the materiality matrix picks topics that matter to stakeholders and the business. Only material topics get targets with an indicator, owner and budget.',
    'u8-circular': 'The circular economy replaces take-make-use-dispose with loops, ranked by the R-ladder from refuse and reduce down to recycle and energy recovery. Carbon is counted by scope, cut where it is largest and offset only what cannot be cut.',
    'u8-hr-cycle': 'Talent is an advantage when the HR cycle, from hire to retire (plan, recruit or cut, select, develop, appraise, pay, retain), works as one system. Five strategic decisions (selection, appraisal, incentives, management development, labour relations) must fit the strategy and each other.',
    'u8-performance': 'Appraisal judges performance against standards of behaviour or results so the firm can train, pay and promote; pay turns that judgement into rewards. Method, goals and bonus weights decide what people do: what you measure and pay for is what you get.',
}
