"""Course material: the teacher's class case (Termoibérica), the class cases with their discussion questions, the slide questions,
plus a theory quick-check (new). Statements are summarised and translated; model answers are written for this page."""
from working import WORK, STEP


T = lambda rows, head, num=(): (
    '<div class="tbl"><table><thead><tr>' + "".join('<th%s>%s</th>' % (' class="num"' if i in num else "", h) for i, h in enumerate(head)) +
    "</tr></thead><tbody>" + "".join("<tr>" + "".join('<td%s>%s</td>' % (' class="num"' if i in num else "", c) for i, c in enumerate(r)) + "</tr>" for r in rows) +
    "</tbody></table></div>")

SLIDES = dict(
    id="qz-c04", kind="course", order=4,
    title="Questions from the slides",
    toc="Slide questions",
    top=[3, 4],
    meta="The quiz and discussion questions that appear in the decks, 4 points",
    card=dict(type="Question bank",
              brief="The quiz and discussion questions from the class slides, each with a worked answer."),
    source="Questions that appear on the course slides (units 2 and 3 of the course), translated. Answers written for this page.",
    questions=[
        dict(pts=1, topic="Value chain: primary activities",
             stem="When evaluating its primary activities, an airline would examine:",
             opts=[("Its employee training programmes", False), ("Baggage handling", True),
                   ("Its criteria for deciding whether to buy or lease aircraft", False), ("The effectiveness of its lobbying", False)],
             why="<p>Baggage handling is part of <b>operations and service</b>, a primary activity. Training is HR management, buy-or-lease is procurement and "
                 "lobbying is firm infrastructure: all support activities.</p>"),
        dict(pts=1, topic="Resources and capabilities",
             stem="Gillette combines several technologies to achieve unprecedented success in the shaving industry. This is an example of its…",
             opts=[("tangible resources", False), ("intangible resources", False), ("organisational capabilities", True), ("strong primary activities", False)],
             why="<p>Combining resources (here, several technologies) into an outcome is a <b>capability</b>: the organisational skill to coordinate resources. "
                 "The technologies themselves are resources; the ability to combine them is the capability.</p>"),
        dict(pts=2, topic="Five forces: a new pizzeria",
             stem="If you were considering opening a new pizzeria in your community, what would the threat of new entrants be? How would you assess the other Porter forces for this industry? Explain.",
             answer="<h4>Analysis</h4><ul><li><b>Threat of new entrants: high.</b> Low capital (a small premises and an oven), no scale economies worth "
                    "having locally, easy access to suppliers, and delivery apps that give any newcomer instant reach. Brand loyalty is weak.</li>"
                    "<li><b>Rivalry: high.</b> Many local pizzerias and chains, similar products, price promotions, and delivery comparison on the same app.</li>"
                    "<li><b>Substitutes: high.</b> Any other takeaway, frozen pizza, cooking at home.</li>"
                    "<li><b>Buyers: medium-high.</b> Individually small but with zero switching costs and prices visible on apps; the aggregators themselves are "
                    "powerful buyers of your capacity (15–30% commission).</li>"
                    "<li><b>Suppliers: low to medium.</b> Commodity ingredients with many suppliers; the exception is the delivery platform if most orders come through it.</li></ul>"
                    "<p class=\"reco\">Conclusion: an unattractive industry on average. Enter only with a clear differentiation (quality, a niche, a location with "
                    "little competition) or a cost advantage, and keep your own ordering channel to limit dependence on aggregators.</p>"),
    ],
)


THEORY = dict(
    id="qz-n12", kind="new", order=12,
    title="Theory quick check: definitions and distinctions",
    toc="Theory quick check",
    top=[2, 3, 4, 6, 7, 9, 10],
    meta="Short theory questions like the ones the exam adds to the case, 10 points",
    card=dict(type="Question bank",
              brief="Ten short questions on definitions and distinctions, like the theory items the exam adds to a case."),
    source="New questions written for this page, built on the definitions the course expects (mission, vision, five forces, VRIO, generic strategies, "
           "Ansoff, the four international strategies, 7S, BSC).",
    questions=[
        dict(pts=1, topic="Mission and vision",
             stem="Which statement is a vision rather than a mission?",
             opts=[("“We design, make and sell efficient heat pumps through certified installers in Iberia.”", False),
                   ("“To be the reference in clean home climate wherever the sun shines.”", True),
                   ("“Quality, trust and long relationships.”", False),
                   ("“Reach 30% of revenue abroad by 2027.”", False)],
             why="<p>A <b>vision</b> is an inspiring image of the future the company wants. The first is a <b>mission</b> (what it does, for whom and how), the "
                 "third are <b>values</b> and the fourth an <b>objective</b>.</p>"),
        dict(pts=1, topic="Stakeholders (Mitchell)",
             stem="A group of neighbours protests urgently against a new plant; it has a legitimate claim but no power over the company. In Mitchell's typology it is a…",
             opts=[("definitive stakeholder", False), ("dependent stakeholder", True), ("dominant stakeholder", False), ("dormant stakeholder", False)],
             why="<p>Legitimacy + urgency without power = <b>dependent</b>: it depends on others with power (regulators, media) to be heard. Power + legitimacy = "
                 "dominant; all three = definitive; power alone = dormant.</p>"),
        dict(pts=1, topic="Five forces",
             stem="Which factor raises the threat of new entrants?",
             opts=[("Strong economies of scale in production", False), ("High switching costs for customers", False),
                   ("Easy access to distribution through online marketplaces", True), ("Incumbents' control of the best locations", False)],
             why="<p>Easy access to distribution lowers an <b>entry barrier</b>, so the threat rises. The other three are barriers that protect incumbents.</p>"),
        dict(pts=1, topic="VRIO",
             stem="A resource is valuable and rare but easy to imitate. According to VRIO it gives…",
             opts=[("a competitive disadvantage", False), ("competitive parity", False), ("a temporary competitive advantage", True), ("a sustained competitive advantage", False)],
             why="<p>Valuable + rare but imitable = <b>temporary advantage</b> (until rivals copy it). Add costly to imitate and organised to exploit it, and it becomes sustained.</p>"),
        dict(pts=1, topic="Generic strategies",
             stem="What is the main risk of being “stuck in the middle”?",
             answer="<p>Trying to be both cheaper and more differentiated without achieving either: costs are higher than the cost leader's and the offer is less "
                    "distinctive than the differentiator's, so the company loses price-sensitive customers to one and quality-seeking customers to the other, and "
                    "earns below-average returns. (Exception: a blue-ocean move that breaks the trade-off by eliminating and reducing costly factors while raising and creating others.)</p>"),
        dict(pts=1, topic="Ansoff",
             stem="A heat-pump maker starts selling its existing units to hotels in Morocco. In Ansoff's matrix this is…",
             opts=[("market penetration", False), ("product development", False), ("market development", True), ("diversification", False)],
             why="<p>Existing product, new market (a new country and segment) = <b>market development</b>.</p>"),
        dict(pts=1, topic="Vertical integration",
             stem="According to transaction-cost logic, when should a company integrate an activity instead of buying it in the market?",
             answer="<p>When the <b>cost of using the market</b> (searching, negotiating, writing and enforcing contracts, the risk of opportunism when assets are "
                    "specific or supply is uncertain) is <b>higher than the cost of organising it inside</b> (administration, loss of focus and flexibility). If "
                    "market transaction costs are lower, outsource (as McDonald's does with its meat suppliers).</p>"),
        dict(pts=1, topic="International strategies",
             stem="Which strategy fits an industry with low pressure for cost reduction and high pressure for local adaptation?",
             opts=[("International", False), ("Multidomestic", True), ("Global standardisation", False), ("Transnational", False)],
             why="<p>Low cost pressure + high local responsiveness = <b>multidomestic</b>: decentralised, products adapted country by country.</p>"),
        dict(pts=1, topic="7S",
             stem="Which are the hard and which the soft S in McKinsey's 7S, and why does the distinction matter?",
             answer="<p><b>Hard</b>: strategy, structure, systems (easy to write down and change by decision). <b>Soft</b>: shared values, style, staff, skills "
                    "(culture and people, slow to change). It matters because implementation usually fails in the soft S: changing the org chart is quick, "
                    "changing values and skills takes years, and the seven must be aligned with shared values at the centre.</p>"),
        dict(pts=1, topic="Balanced Scorecard",
             stem="Name the four BSC perspectives in their causal order and give one indicator for each.",
             answer="<p><b>Learning and growth</b> (staff turnover, hours of training) → <b>internal processes</b> (lead time, defect rate) → <b>customers</b> "
                    "(satisfaction, retention, market share) → <b>financial</b> (revenue growth, margin, ROI). Improvements at the base drive the results at the top; "
                    "the strategy map draws these cause-and-effect arrows.</p>"),
    ],
)


CASES = [SLIDES, THEORY]
