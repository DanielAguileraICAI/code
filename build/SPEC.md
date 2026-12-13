# How to write content for the CODE study page

The page is a study site for the CODE course (Creación, Organización y Dirección de Empresas: business strategy) at Comillas ICAI.
Its final exam is a **business case** (like the class case Termoibérica): a narrative, exhibits with numbers and 6–9 questions
worth 10 points that ask you to apply the course tools, plus a few theory questions. The page has three views: **Theory** (one
diagram-first unit per topic), **Summary** (built automatically from the theory steps) and **Practice** (the case bank).

Everything here is Python that `build/build.py` turns into one self-contained `index.html`. Layout, CSS and scripts are copied
from the author's Deep Learning study page; you only write content.

## Language and tone

- **English**, plain and direct, short sentences. The reader is an engineering master's student.
- The course slides and the exam are in **Spanish**: the first time a tool or key term appears in a unit, give the Spanish course
  name in brackets, e.g. "value chain (cadena de valor)", "five forces (5 fuerzas)", "implementation (implantación)".
- Numbers in English style: `12.4`, `1,400`, `9.8%`, money as `€184m` (or `€2.3bn`, `€450k`).
- No em dashes between words; use a colon, comma or brackets. No filler ("it is important to note", "in today's world").
- Do not copy slide text: explain in your own words. Do not quote copyrighted cases (the McDonald's HBS case, etc.).
- **No real people's names** except well-known public figures in a public business context (e.g. "Amazon's founder"); never name
  the course teachers. Fictional companies and people in new cases are fine and preferred.
- Theory may cite real companies as short illustrations (Inditex, Starbucks, Netflix…) with facts that are public and broadly
  known; do not invent figures about real companies. New exam-style cases use **fictional** companies.

## Theory units: `build/content/uNN.py`

Copy the structure of `build/content/u01.py` (read it first, it is the exemplar). A module defines:

```python
N = 3                                # unit number
TITLE = "The environment: PESTEL, five forces and the Diamond"
SHORT = "External environment"      # used in the sidebar and filters
INTRO = ["<paragraph html>", ...]   # 2–3 paragraphs: what the unit is for in the exam, which course case it comes from
KEYWORDS = [("Term (término)", "one-line definition"), ...]   # 5–8
SM_BIG = dict(title=..., sm=[...], rule=...)   # optional: one wide summary card (e.g. a checklist)
CHAPTERS = [dict(
    title="Porter's five forces",   # concrete, like a chapter of handwritten notes; not "Introduction to…"
    lead="One sentence under the chapter heading.",
    mini=mini_svg(),                # 200x110 mini diagram for the "at a glance" grid
    gl="One-line takeaway under the mini diagram (≤ 120 chars).",
    steps=[dict(                    # usually 1 step per chapter, at most 2
        id="u3-five-forces",        # must start with u<N>- ; unique; lowercase-with-dashes
        title="…",                  # the step heading
        kp="Key point: 2–3 sentences, the core idea.",
        fig=main_svg(),             # 640 wide, purpose-made diagram of the mechanism
        cap="Figure caption: what the reader sees.",
        how=["paragraph", "paragraph", "paragraph"],   # 2–4 paragraphs: how it works and how to use it in the case, with a numeric example
        trap="One exam trap (optional but usually there).",
        more='<div class="tbl"><table>…</table></div>',  # optional "see more" (tables, extra lists)
        sm=["summary bullet", "summary bullet"],        # 2–3 bullets for the Summary view: what to SAY in the case
        rule="The one rule to remember.",               # one line
    )],
)]
EXS = [("question html", "answer html"), ...]   # 4–6 worked mini cases with numbers; the build adds them as the last chapter
```

Rules for theory:
- **Diagram first.** Every step has a purpose-made SVG that shows the mechanism: labelled arrows, the factors that drive the
  result, a small worked number where it helps (e.g. a BCG matrix with three real-looking dots and their sizes, a break-even
  chart with the lines and the crossing labelled). No decorative figures, no copies of slide images, no generic clip art.
- Each chapter's **mini** diagram (200×110) is drawn new and compact; it is not a shrunken copy of the main figure. Font 9–10.5.
- Main figures: `Svg(640, H, "aria label")`, font sizes 10–13, H usually 240–400.
- Merge the author's frameworks with the course: where they add numbers or structure (profit tree, market
  sizing, M&A synergies, industry drivers), use them; where the course adds a tool (PESTEL, VRIO, 7S…), teach the tool and show
  how it is applied to a case. Never say on the page where the map, a framework or a method comes from: call it "the case map"
  or name the course tool.
- Each `how` should include **how to use it in the exam answer**: which case question triggers it, what a good answer says, with
  numbers.
- Use the Termoibérica class case and the course cases (El Bulli, McDonald's, Inditex, Starbucks, Disney, Netflix, Ikea, Glovo,
  Amazon in emerging markets, Mapfre in Latin America) as illustrations where natural.
- Cross-reference other steps as text ("see 6.4.1"), not as links (links are checked; plain text is safe). If you do link, only
  use ids from the outline below.

## The SVG helpers (`build/svg.py`)

Read the docstrings in `svg.py`. The main ones:

- `s = Svg(640, 300, "aria label")` … `s.render()` returns the `<svg>` string.
- `s.box(x, y, w, h, "text with **bold**", tone="blue", title="Bold heading", size=11, align="middle")`: wraps text automatically.
- `s.text(x, y, "text", size=11, color="muted", anchor="start", bold=True, valign="middle")`; `"\n"` breaks lines.
- `s.arrow(x1, y1, x2, y2, label="drives", color="blue", curve=20, dash=True, head="both")`.
- `s.line`, `s.rect`, `s.circle(cx, cy, r, tone, text)`, `s.path(d, head="end")`, `s.polygon`, `s.pill(x, y, "label", tone)`, `s.vtext`.
- Composites: `s.flow([...], x, y, w, h)`, `s.matrix(x, y, w, h, rows, cols, cells, xlabel=..., ylabel=..., xticks=..., yticks=..., tones=...)`,
  `s.hbars(...)`, `s.vbars(...)`, `s.tree(x, y, ("root", [("child", [...]), "leaf"]))`, `s.hub(cx, cy, "centre", [spokes])`, `s.legend(...)`.
- Tones: `grey white blue orange green red purple solid_blue solid_orange solid_green solid_red solid_dark dashed none`.
  Colours by name: `fg muted line light grey blue orange green red purple` (+ `_s` soft variants), or `#hex`.
- House palette: blue = the main idea / the tool, orange = the case or the warning, green = good outcome / recommendation,
  red = risk / failure, grey = neutral context. Text is dark (#17202e) or muted (#576274).

**Check your figures visually**: `python3 build/preview.py u03` writes `build/previews/u03.png`; open it with the Read tool and fix
any text that overflows a box, overlaps another label or runs off the canvas. Text width is estimated, so leave margin. Repeat
until clean.

## Case modules: `build/cases/<name>.py`

```python
CASES = [dict(
    id="qz-n03",                  # qz-n.. for new cases, qz-c.. for course material
    kind="new",                   # "new" or "course"
    order=3,                      # sort order inside its kind
    title="Nordvía Bikes: going abroad",      # fictional company: title + the theme
    toc="Nordvía Bikes",          # short name for the sidebar
    top=[9, 5],                   # units the case tests (ints), main one first
    meta="International strategy, 10 points, about 90 minutes",
    source="New case written for this page in the style of the Termoibérica class case. Fictional company and data.",
    context=["<p>…</p>", ...],    # the narrative: 600–1,000 words, in sections with <p><b>1. Heading.</b> …</p>
    exhibits=[dict(title="Exhibit 1. Results by country, 2026 (€m)", html='<div class="tbl"><table>…</table></div>'), ...],
    questions=[
        dict(pts=1.5, topic="Internationalisation matrix", stem="Question text (may contain <ul>).", answer="model answer html"),
        dict(pts=0.5, topic="Theory", stem="…", opts=[("option", False), ("option", True), ...], why="why the right one is right"),
    ],
)]
```

Rules for cases:
- Imitate the teacher's class case: a realistic company story with a dilemma for the board, numbers in exhibits (a results
  table with actual vs plan, market data, cost structure…) and often an exhibit of quotes ("voices of the organisation").
- 5–8 questions, **10 points in total**, each naming the tool it wants ("Apply the five forces…", "Use the 7S…") and asking for
  case evidence; the last one is an **integrating question** ("You are the CEO: write the one-page proposal for the board…").
  One or two short theory questions (open or single choice) are welcome, as the real exam has some.
- **Model answers** (`answer`): this is what the student learns from. Use this shape:
  `<h4>Structure</h4><p>how to organise the answer</p><h4>Analysis</h4><ul><li>…with the case numbers, calculated…</li></ul><h4>Recommendation</h4><p class="reco">…</p>`
  Adapt the headings to the question (e.g. a 7S answer is a list per S; a theory question needs no recommendation). Every
  number you quote must follow from the exhibits; show the calculation (e.g. "12.4 / 24 = 52%"). Double-check arithmetic.
- Tables: `<div class="tbl"><table><thead><tr><th>…</th><th class="num">2026</th></tr></thead><tbody><tr><td>…</td><td class="num">12.4</td></tr></tbody></table></div>`.
- Run `python3 build/check.py <module>` until it prints OK.

## Do not

- Do not edit `build.py`, `svg.py`, `check.py`, `preview.py`, `assets/`, `content/u01.py` or other people's modules. If a
  helper is missing, write the SVG by hand with `s.raw(...)`, `s.path(...)` etc. inside your own module.
- Do not commit, push or run git. Do not write outside `build/content/`, `build/cases/` and `build/previews/`.
- Do not put any personal data (emails, names of students or teachers) on the page.

## Outline (fixed: titles may be polished, ids and order may not change)

| Unit | Title | Chapters (step id) |
|---|---|---|
| 1 | The exam case: map and method | process `u1-process`, levels `u1-levels`, answer `u1-answer` |
| 2 | Purpose and starting point: mission, stakeholders and lean startup (M1, El Bulli) | mission/vision/values/purpose `u2-mvv`; objectives SMART and OKR `u2-objectives`; stakeholder map (Mitchell: power, legitimacy, urgency; plus power–interest grid) `u2-stakeholders`; value creation and firm–industry fit `u2-value`; Lean Startup: build–measure–learn, MVP, pivot, innovation types `u2-lean`; Business Model Canvas and Lean Canvas `u2-bmc` |
| 3 | The environment: PESTEL, five forces and the Diamond (M2, McDonald's) | general vs specific environment `u3-environments`; PESTEL and strategic profile `u3-pestel`; five forces with their drivers `u3-five-forces`; Porter's Diamond and clusters `u3-diamond`; strategic groups and competitive intelligence `u3-groups`; market sizing top-down and bottom-up `u3-sizing` |
| 4 | Inside the company: SWOT, value chain, VRIO and portfolios (M3, Inditex) | SWOT and cross-SWOT `u4-swot`; value chain `u4-value-chain`; resources, capabilities and VRIO `u4-vrio`; benchmarking `u4-benchmarking`; BCG matrix `u4-bcg`; McKinsey/GE matrix `u4-ge`; ADL matrix `u4-adl` |
| 5 | The numbers: profit tree, break-even and NPV (from the author's frameworks) | profit tree `u5-profit-tree`; fixed/variable costs and break-even `u5-breakeven`; operating leverage DOL `u5-dol`; payback, NPV, IRR `u5-npv`; unit economics CAC/LTV/churn `u5-unit-economics`; margins, ROI, ROE, EBITDA `u5-kpis` |
| 6 | How to compete: cost, differentiation and blue ocean (M4, Starbucks) | competitive advantage and generic strategies `u6-generic`; sources of cost and differentiation in the value chain `u6-sources`; each strategy vs the five forces and its risks `u6-risks`; Bowman's clock `u6-bowman`; blue ocean: strategy canvas and ERRC `u6-blue-ocean`; industry life cycle and strategies in decline `u6-life-cycle` |
| 7 | Growth: Ansoff, integration, diversification and M&A (M5, Disney) | Ansoff `u7-ansoff`; vertical integration and transaction costs `u7-integration`; related and unrelated diversification, parenting `u7-diversification`; organic, alliances or M&A (alliance types) `u7-modes`; M&A synergies, premium, risks, defences `u7-ma`; restructuring and exit `u7-restructuring` |
| 8 | Competing through technology, sustainability and talent (M6 Netflix, M7 Ikea, M8 Glovo) | digital business models (MIT CISR DBM, 4 models) `u8-dbm`; platforms, ecosystems, D2C, subscription `u8-platforms`; ESG, SDGs and materiality `u8-esg`; circular economy and decarbonisation `u8-circular`; from hire to retire (HR cycle) `u8-hr-cycle`; performance appraisal and pay `u8-performance` |
| 9 | Going abroad: international strategy (M9, Amazon in emerging markets) | motives and risks `u9-motives`; internationalisation matrix (global integration vs local responsiveness, 4 strategies) `u9-matrix`; entry modes `u9-entry`; CAGE distance `u9-cage`; ADDING `u9-adding`; regional vs global, RATs and CATs `u9-regional` |
| 10 | Making it happen: implementation and control (M10, Mapfre in Latin America) | formulation × implementation matrix `u10-matrix`; McKinsey 7S `u10-7s`; structure follows strategy `u10-structure`; change: Lewin and resistance `u10-change`; leadership and governance `u10-leadership`; planning and control systems, responsibility centres `u10-control`; Balanced Scorecard and strategy map `u10-bsc` |
| 11 | Industries: what drives each sector (author's Industrias sheet) | airlines `u11-airlines`; logistics `u11-logistics`; banking and payments `u11-banking`; insurance `u11-insurance`; energy `u11-energy`; automotive `u11-automotive`; pharma `u11-pharma`; retail, fashion and restaurants `u11-retail`; media, platforms and press `u11-media`; industrial B2B manufacturing `u11-industrial`; construction, real estate and public sector `u11-construction` |
| 12 | Case templates: one structure per type of case (the author's case-types sheet) | market entry `u12-market-entry`; M&A `u12-ma`; raising profitability `u12-profitability`; growth strategy `u12-growth`; comparing business models `u12-business-models`; supply chain and operations (OEE) `u12-operations`; launching a product or startup `u12-launch`; a plan that is not delivering `u12-turnaround`; reading the exhibits `u12-exhibits` |

Course cases (`build/cases/course.py`, written by the lead): `qz-c01` Termoibérica, `qz-c02` McDonald's, `qz-c03` El Bulli, `qz-c04` theory questions.

## Sources (read only, not in this repo)

- Text extracts of the course decks (one `.txt` per deck), including the teacher's study sheet with the scope per module and the
  Termoibérica class case.
- The author's own frameworks: an XMind map (sheets: factors, case types, industries), the MegaFramework PDF and
  the industries summary PDF. Their content is in `build/framework/*.txt`.
- The original slides (PDF), kept in the course folder.
