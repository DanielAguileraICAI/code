"""Course material: the teacher's class case (Termoibérica), the class cases with their discussion questions, the slide questions,
plus a theory quick-check (new). Statements are summarised and translated; model answers are written for this page."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

BULLI = dict(
    id="qz-c03", kind="course", order=3,
    title="elBulli: purpose, strategy levels and stakeholders",
    toc="elBulli (class case)",
    top=[2, 1],
    meta="Strategy basics, mission and stakeholders, 10 points",
    card=dict(sector="Fine dining", type="Strategy basics and stakeholders",
              brief="Ferran Adrià's restaurant, five times the world's best, served about 8,000 diners a season, lived off books, products and partnerships, and had to decide what to become.",
              ask="Is elBulli a business, what is its strategy at each level, and where should it go?"),
    doc=dict(run="Creación, Organización y Dirección de Empresas, 2026-2027", tag="elBulli case, class case",
             title="elBulli: the best restaurant in the world, but is it a business?",
             sub="Case on purpose, levels of strategy and stakeholders"),
    source="The class case of module 1: the questions are the ones the intro deck asks about elBulli; points were added here for practice. "
           "There is no case text: the statement is written in the course format from widely reported public facts and is set at the end of "
           "2009; the figures are approximate, as published in the press.",
    context=[
        "<h4>1. elBulli: from a mini-golf to the best restaurant in the world</h4>",
        "<p>At the end of 2009 elBulli had just been named the best restaurant in the world for the fourth year running and the fifth time in eight "
        "years. It had held three Michelin stars since 1997, its chef had appeared on the cover of The New York Times Magazine and had been invited "
        "to documenta, the contemporary art exhibition in Kassel. Yet the restaurant at the centre of all this served about fifty guests a night, "
        "opened only half the year and, by most accounts, did not make money. Its chef, Ferran Adrià, and his partner, Juli Soler, had to decide "
        "what elBulli should become.</p>",
        "<p><b>Origins.</b> In 1961 a German couple, Hans and Marketa Schilling, opened a mini-golf course at Cala Montjoi, a small cove near Roses on "
        "the Costa Brava that is reached by a narrow, winding road. They named the place after their French bulldogs. Over the next years it "
        "became a beach bar and grill and then a restaurant serving French-style cooking, which won its first Michelin star in 1976. In 1981 Juli "
        "Soler joined as manager; he would run the dining room and the business side while the kitchen found its own voice.</p>",
        "<p><b>The chef.</b> Ferran Adrià was born in 1962 in L'Hospitalet de Llobregat, next to Barcelona. He started as a dishwasher in a hotel in "
        "Ibiza, learnt classical cooking in professional kitchens and, in 1983, during his military service, spent a month as a trainee at elBulli. He "
        "joined the kitchen in 1984 and by 1987 was its sole head chef. In 1990, the year the restaurant won its second Michelin star, Adrià and Soler "
        "bought it from the Schillings. The third star came in 1997.</p>",
        "<p>For its first years under Adrià the kitchen worked like other great restaurants of the time, reproducing and refining French haute cuisine. "
        "The turn came when Adrià decided that elBulli should not copy but create: a dish would be judged by whether it was new, and the restaurant "
        "would exist to explore what cooking could be.</p>",
        "<h4>2. A method for creating</h4>",
        "<p><b>Techniques and concepts.</b> From the 1990s the kitchen developed a stream of techniques and ideas that spread around the world: foams "
        "made with a siphon, hot jellies, spherification (liquids served in spheres with a thin skin that bursts in the mouth), deconstructed versions "
        "of familiar dishes, and constant play with temperatures, textures and the order of a meal. Dinner became a tasting menu of some thirty or more "
        "small dishes designed to surprise, amuse and make guests think about what they were eating. The press called it molecular gastronomy; in 2006 "
        "Adrià signed, with the chefs Heston Blumenthal and Thomas Keller and the food writer Harold McGee, a public statement rejecting the label and "
        "explaining that their aim was excellence and creativity, not science for its own sake.</p>",
        "<p><b>The workshop.</b> To protect creativity from the daily pressure of service, elBulli separated the two. In 1998 it opened elBulliTaller, a "
        "workshop in the centre of Barcelona, where Ferran Adrià, his brother Albert Adrià and Oriol Castro spent the months when the restaurant was "
        "closed experimenting with products and techniques. Ideas were tested, failures recorded and every dish photographed, described and numbered "
        "in a general catalogue, published in successive book volumes. The menu was renewed every season.</p>",
        "<p><b>The season.</b> The restaurant opened only about six months a year, for dinner only, for some fifty guests a night: about 8,000 diners "
        "a season. Requests for tables were reported to exceed a million a year, with some reports speaking of two million, so the vast majority of "
        "those who asked never got in. Guests travelled from all over the world to a cove at the end of a mountain road for a single dinner.</p>",
        "<p><b>The team.</b> The kitchen included many young cooks from around the world who worked a season as unpaid trainees to learn the method; "
        "a stage at elBulli became one of the most prized lines on a cook's CV, and many former trainees went on to lead their own restaurants. Soler "
        "led the dining room, where the waiters' role was to explain and pace a long, unusual meal.</p>",
        "<p><b>Sharing.</b> Unlike chefs who guard their recipes, elBulli published its work. The catalogues described dishes and techniques in detail, "
        "and restaurants around the world adopted foams, spheres and tasting menus of many small courses. Spanish cooking, long seen as a follower of "
        "France, became a reference; in 2003 The New York Times Magazine put Adrià on its cover in a story on Spain as the new centre of creative "
        "cuisine.</p>",
        "<h4>3. The business around the restaurant</h4>",
        "<p>The restaurant was not designed to maximise revenue. It had very few seats, closed for half the year, kept a large team in the kitchen and "
        "the dining room and paid for a workshop that produced no direct income. Adrià said publicly that the restaurant itself did not make money; "
        "what made money was the reputation it created, used by a set of activities around it.</p>",
        "<p><b>Books.</b> Besides the general catalogues, aimed at professionals, elBulli published books for a wider public, such as A Day at elBulli "
        "(2008), which followed a full day of the restaurant. <b>Products.</b> With Albert Adrià, the group launched Texturas, a range of ingredients "
        "such as gelling and spherification agents that let professional and home cooks use elBulli's techniques. <b>Partnerships.</b> In 2004 Adrià "
        "and the hotel group NH Hoteles launched Fast Good, a fast-food concept based on quality ingredients; elBulli also took charge of the cooking "
        "at the Hacienda Benazuza, a hotel near Seville, and worked with food and drink companies on new products. <b>Catering.</b> An elBulli catering "
        "business served events.</p>",
        T([
            ["Restaurant at Cala Montjoi", "About fifty guests a night, dinner only, about six months a year", "Showcase: creates the experience, the reputation and the awards; by most accounts loses money"],
            ["elBulliTaller workshop (Barcelona, from 1998)", "Creation during the months the restaurant is closed", "The source of new dishes and techniques; a pure cost"],
            ["Catalogues and books", "Document every dish; books for professionals and for the public", "Share knowledge, build authority, bring income"],
            ["Texturas products", "Ingredients for elBulli's techniques, sold to professional and home cooks", "Turn techniques into a product others can buy"],
            ["Partnerships and catering", "Fast Good with NH Hoteles (2004), the Hacienda Benazuza hotel, work for food and drink companies, events", "Bring income from the brand and the know-how"],
        ], ["Activity", "What it does", "Role in the model"]),
        "<p><b>Recognition.</b> In the ranking of the world's fifty best restaurants published by Restaurant magazine and voted by a panel of chefs, "
        "critics and food writers, elBulli came first in 2002 and again every year from 2006 to 2009. In 2007 Adrià's participation in documenta 12 took cooking into one of the world's major art exhibitions, a sign of how far his work had travelled beyond restaurants.</p>",
        "<h4>4. The tensions</h4>",
        "<p><b>Economics.</b> With more than a hundred requests for every place available in a season, elBulli could have opened more nights, added "
        "seats or raised prices sharply. It did none of these, because each would have taken time and attention away from creation. The value it "
        "created was enormous, but the restaurant captured little of it; the rest of the activities paid for the difference.</p>",
        "<p><b>Creativity.</b> The method demanded that each season surprise more than the last. A dish that had astonished guests a few years earlier "
        "might now be served in restaurants on several continents, so elBulli had to keep moving ahead of its own imitators. Creation depended heavily "
        "on a small group of people, above all on Adrià himself.</p>",
        "<p><b>People.</b> The model relied on a stream of talented young cooks willing to work for a season without pay, on a loyal core team, and on "
        "a front of house able to deliver a long and demanding experience night after night. Soler and Adrià had built the restaurant together for "
        "more than twenty years.</p>",
        "<p><b>Identity.</b> elBulli was described at the same time as a restaurant, a laboratory, a school and a creative brand. Each description "
        "suggested a different future, different priorities and a different way of paying for it.</p>",
        "<h4>5. The decision</h4>",
        "<p>At the end of 2009 Adrià and Soler had to decide what elBulli should be in the next decade. The options were broad: keep the restaurant "
        "as it was, funded by the activities around it; turn it into a conventional business with more covers and higher prices; or transform elBulli "
        "into something that was no longer, above all, a restaurant. Keeping things as they were meant accepting that the most famous part of elBulli would always depend on the others to survive. Growing the restaurant meant more services, more staff and less time for the workshop. Transforming it meant giving up the place that had made elBulli famous, and finding another way to create, share and pay for its work. Each choice would affect the team, the young cooks who came to learn, the guests "
        "and critics who built the reputation, the partner companies and the local area around Cala Montjoi. Before deciding, they need a clear "
        "answer to four questions:</p>",
        "<ol><li>Where elBulli stands today: why it is considered the best restaurant in the world and what challenges it faces.</li>"
        "<li>Whether elBulli is a business, whether it could be and whether it should be, and what strategy it follows at the corporate, competitive "
        "and functional levels.</li>"
        "<li>What its mission and vision should be, whether creativity or customers come first, and which stakeholders matter.</li>"
        "<li>Where elBulli should go and how it would get there.</li></ol>",
        "<p>Whatever they choose will be watched by cooks and critics all over the world. The hardest part is not finding money, which the brand can "
        "attract, but deciding what elBulli exists for.</p>",
    ],
    exhibits=[
        dict(title="Exhibit 1. Milestones, 1961 to 2009", html=T([
            ["1961", "Hans and Marketa Schilling open a mini-golf at Cala Montjoi, near Roses"],
            ["1976", "First Michelin star"],
            ["1981", "Juli Soler joins as manager"],
            ["1983 and 1984", "Ferran Adrià spends a month as a trainee and then joins the kitchen"],
            ["1987", "Adrià becomes sole head chef"],
            ["1990", "Second Michelin star; Adrià and Soler buy the restaurant"],
            ["1997", "Third Michelin star"],
            ["1998", "The elBulliTaller workshop opens in Barcelona"],
            ["2002", "First place in the world's fifty best restaurants"],
            ["2003", "Cover of The New York Times Magazine"],
            ["2004", "Fast Good launched with NH Hoteles"],
            ["2006", "Public statement with other chefs on the new cooking; first place again"],
            ["2007", "Adrià takes part in documenta 12, Kassel; first place"],
            ["2008", "A Day at elBulli published; first place"],
            ["2009", "First place for the fifth time"],
        ], ["Year", "Event"])),
        dict(title="Exhibit 2. The restaurant in figures (approximate, as widely reported)", html=T([
            ["Guests per night", "About 50"],
            ["Months open per year", "About 6, dinner only"],
            ["Diners per season", "About 8,000"],
            ["Reservation requests per year", "More than 1 million (some reports: 2 million)"],
            ["Dishes in the tasting menu", "About 30 or more"],
            ["Months a year in the workshop", "About 6"],
            ["Michelin stars", "3, since 1997"],
            ["First place in the world's fifty best restaurants", "5 times: 2002 and 2006 to 2009"],
        ], ["Item", "Figure"])),
    ],
    questions=[
        dict(pts=2, topic="Where are we now?",
             stem="Where is elBulli now? Why is it the best restaurant in the world, and what are its challenges?",
             answer="<h4>Structure</h4><p>Situation analysis: internal (what makes it unique) and external (what is changing), ending in the challenges.</p>"
                    "<h4>Analysis</h4><ul><li><b>Why the best</b>: a capability for radical culinary innovation (new techniques, a new menu every season), a "
                    "creative process separated from service (six months of workshop), a team and a chef with unmatched reputation, and a unique experience. In VRIO "
                    "terms the creative capability is valuable, rare, hard to imitate (tacit, path-dependent, socially complex) and organised by the workshop.</li>"
                    "<li><b>Challenges</b>: the restaurant loses money (8,000 covers a season cannot pay a large creative team); dependence on one chef; the pressure "
                    "to keep surprising every year; imitation of its techniques by other restaurants.</li></ul>"
                    "<p class=\"reco\">Conclusion: elBulli is a world-class creative laboratory whose restaurant is not, on its own, a sustainable business.</p>"),
        dict(pts=1.5, topic="Is elBulli a business?",
             stem="Is elBulli a business? Could it be? Should it be?",
             answer="<p><b>As a restaurant, no</b>: it creates enormous value (more than a million requests for about 8,000 places a season means willingness to pay far above the price) "
                    "but captures little of it, because capacity is tiny and prices are kept accessible for haute cuisine.</p>"
                    "<p><b>It could be</b> if it captured more value: more covers, higher prices or auctions, or monetising the knowledge it creates (books, "
                    "products such as Texturas, partnerships), which is what the wider group did.</p>"
                    "<p class=\"reco\"><b>Should it be?</b> Only if that does not destroy what creates the value: the purpose is creativity, not profit. The right answer "
                    "keeps the creative core protected (a foundation or a lab) and lets separate businesses capture value from the brand and the knowledge.</p>"),
        dict(pts=2, topic="The three levels of strategy",
             stem="Which strategy does elBulli follow? Answer at the three levels: corporate (which other businesses, and why), competitive and functional (which "
                  "teams it needs and what they must excel at).",
             answer="<ul><li><b>Corporate</b>: the group diversifies into related businesses that monetise the brand and the creative knowledge: books, the Texturas "
                    "products, work for food and drink companies, catering, a hotel and the Fast Good fast-food concept. They are related diversification: they share the brand and the know-how, and they fund the lab.</li>"
                    "<li><b>Competitive</b>: <b>differentiation focus</b>: a unique, innovative experience for a tiny global niche of gastronomes; price is not the lever.</li>"
                    "<li><b>Functional</b>: a creative team (workshop) that must excel at innovation and documentation; a kitchen team that must excel at precise, "
                    "consistent execution of complex dishes; a front-of-house team that must excel at the experience. HR is key: young cooks come for the learning.</li></ul>"),
        dict(pts=1.5, topic="Mission, vision and creativity",
             stem="What do you think of elBulli's creative process? Should creativity or customers come first? Write a mission and a vision for elBulli.",
             answer="<p>The creative process is the core capability: closing half the year to create is what makes the experience impossible to copy. Creativity "
                    "comes first <b>for elBulli</b> because its value proposition is surprise; customers come to be surprised, so serving them means innovating. A "
                    "mass-market restaurant would put customer feedback first.</p>"
                    "<p><b>Mission</b>: to create new culinary experiences through constant creativity and to share the knowledge with the world of gastronomy. "
                    "<b>Vision</b>: to be the reference laboratory of culinary innovation. <b>Values</b>: creativity, freedom, rigour, generosity in sharing.</p>"),
        dict(pts=1.5, topic="Stakeholders",
             stem="Which stakeholders matter for elBulli, and how would you classify them?",
             answer="<p>Use Mitchell's attributes (power, legitimacy, urgency):</p><ul>"
                    "<li><b>Definitive</b> (all three): the chef and partners (owners), the creative and kitchen team.</li>"
                    "<li><b>Dominant</b> (power and legitimacy): diners and the gastronomic critics and guides that make the reputation; partner businesses that fund the lab.</li>"
                    "<li><b>Dependent or latent</b>: suppliers of rare products, the local community of Roses and the area around Cala Montjoi, young cooks who want to train there.</li></ul>"
                    "<p class=\"reco\">Implication: the business model must keep the team and the reputation-makers on board; the money comes from the related businesses, not from diners.</p>"),
        dict(pts=1.5, topic="Where to go and how",
             stem="Where should elBulli go, what could it become, and how would it get there?",
             answer="<p>Two coherent paths: (a) <b>keep the restaurant</b> but capture more value (more covers or higher prices) and protect the creative season; "
                    "(b) <b>turn into a foundation and lab</b> that creates and shares knowledge, funded by books, products and partnerships. Path (b) "
                    "fits the purpose and the economics (the restaurant lost money) and is what happened in 2011.</p>"
                    "<p class=\"reco\">How: separate the creative core (non-profit lab) from the businesses that monetise it, sign partnerships with food and tech "
                    "companies, and measure success by innovation output and reach, not covers.</p>"),
    ],
)


CASES = [BULLI]
