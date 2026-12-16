"""The case tools: the frameworks picked from the course's final-exam study sheet, in its order and with their real names.
Only analysis frameworks the sheet names; concepts it merely defines stay in the theory. The value stick is not on the sheet.
The slides are one flat list (no topics or units): `tema` only records where the sheet puts each tool.

Each tool is one slide in the summary's tool show. Fields:
    tema   topic number on the sheet (1-10)
    es, en the tool's real name
    step   the theory step it comes from (its id; the slide links there)
    fn     figure function in bilingual/uNN.py drawing the slide; if missing, the step's framework figure is used
    kw     regex that finds the tool in worked examples (unit and step questions), case-insensitive
"""

TEMAS = {
    1: ("Introducción a la estrategia", "Introduction to strategy"),
    2: ("Análisis estratégico: factores externos", "Strategic analysis: external factors"),
    3: ("Análisis estratégico: factores internos", "Strategic analysis: internal factors"),
    4: ("Estrategias competitivas", "Competitive strategies"),
    5: ("Estrategias corporativas", "Corporate strategies"),
    6: ("Competir desde la tecnología", "Competing through technology"),
    7: ("Competir desde la sostenibilidad", "Competing through sustainability"),
    8: ("Competir desde el talento", "Competing through talent"),
    9: ("Competir desde la globalización", "Competing through globalisation"),
    10: ("Implantación estratégica", "Strategy implementation"),
}

TOOLS = [   # in the order a case analysis uses them: identity, environment, industry, firm, synthesis, strategy, implementation
    (1, "Misión, visión, valores y propósito", "Mission, vision, values and purpose", "u2-mvv", "tool_mvv",
     r"misi[oó]n|visi[oó]n|prop[oó]sito|mission|vision|purpose"),
    (1, "Grupos de interés", "Stakeholders", "u2-stakeholders", "tool_stakeholders",
     r"mitchell|mendelow|grupos? de inter[eé]s|stakeholder|legitimidad|legitimacy"),
    (2, "PESTEL", "PESTEL", "u3-pestel", "tool_pestel", r"pestel"),
    (2, "Cinco fuerzas de Porter", "Porter's five forces", "u3-five-forces", "tool_five_forces",
     r"cinco fuerzas|five forces|5 fuerzas|rivalidad|rivalry|sustitutiv|substitut|nuevos entrantes|new entrants"),
    (2, "Diamante de Porter", "Porter's diamond", "u3-diamond", "tool_diamond", r"diamante|diamond"),
    (3, "Cadena de valor", "Value chain", "u4-value-chain", "tool_value_chain", r"cadena de valor|value chain"),
    (3, "VRIO", "VRIO", "u4-vrio", "tool_vrio", r"vrio|vrin|\brbv\b|recursos y capacidades|resources and capabilities"),
    (3, "DAFO", "SWOT", "u4-swot", "tool_swot", r"dafo|swot|came"),
    (4, "Costes o diferenciación", "Cost or differentiation", "u6-generic", "tool_generic",
     r"liderazgo en costes|cost leadership|diferenciaci[oó]n|differentiation|gen[eé]ric"),
    (4, "Reloj de Bowman", "Bowman's strategy clock", "u6-bowman", "tool_bowman", r"bowman"),
    (3, "Matriz BCG", "BCG matrix", "u4-bcg", "tool_bcg", r"\bbcg\b|vaca lechera|cash cow"),
    (3, "Matriz McKinsey", "McKinsey matrix", "u4-ge", "tool_ge", r"mckinsey|\bge\b|general electric"),
    (3, "Matriz ADL", "ADL matrix", "u4-adl", "tool_adl", r"\badl\b|arthur d"),
    (5, "Matriz de Ansoff", "Ansoff matrix", "u7-ansoff", "tool_ansoff", r"ansoff"),
    (5, "Integración vertical", "Vertical integration", "u7-integration", "tool_integration",
     r"integraci[oó]n vertical|vertical integration|integrar"),
    (5, "Diversificación", "Diversification", "u7-diversification", "tool_diversification", r"diversific"),
    (9, "Matriz de internacionalización", "Internationalisation matrix", "u9-matrix", "tool_intl_matrix",
     r"internacionalizaci[oó]n|internationali[sz]ation|multidom[eé]stic|transnacional|transnational"),
    (6, "Plataforma", "Platform", "u8-platforms", "tool_platform", r"plataforma|platform"),
    (6, "MIT-Harvard Digital Business Model", "MIT-Harvard Digital Business Model", "u8-dbm", "tool_dbm",
     r"\bmit\b|digital business model|modelo de negocio digital"),
    (7, "ESG", "ESG", "u8-esg", "tool_esg", r"\besg\b|\basg\b"),
    (7, "Economía circular", "Circular economy", "u8-circular", "tool_circular", r"circular"),
    (1, "Lean Startup", "Lean Startup", "u2-lean", "tool_lean_cycle", r"lean|mvp|producto m[ií]nimo|minimum viable|pivot"),
    (8, "Ciclo de RRHH", "Hire-to-retire model", "u8-hr-cycle", "tool_hire_to_retire",
     r"hire|retire|talento|talent|selecci[oó]n|recruit"),
    (10, "Modelo de las 7S", "McKinsey 7S model", "u10-7s", "tool_7s", r"\b7s\b|7 s\b"),
    (10, "Cuadro de mando integral", "Balanced Scorecard", "u10-bsc", "tool_bsc",
     r"balanced scorecard|cuadro de mando|\bcmi\b|\bbsc\b"),
]

# the tools map groups the tools by the kind of analysis they give, in the order a case uses them; the names are the case map's
# branches (framework/mega.txt), with the outside and the control branches merged. Every tool sits in exactly one bucket.
BUCKETS = [
    ("Propósito y grupos de interés", "Purpose and stakeholders", ["tool_mvv", "tool_stakeholders"]),
    ("Entorno y sector", "Environment and industry", ["tool_pestel", "tool_five_forces", "tool_diamond"]),
    ("Dentro de la empresa", "Inside the company", ["tool_value_chain", "tool_vrio", "tool_swot"]),
    ("Estrategia competitiva", "Competitive strategy", ["tool_generic", "tool_bowman"]),
    ("Estrategia corporativa", "Corporate strategy", ["tool_bcg", "tool_ge", "tool_adl", "tool_ansoff", "tool_integration", "tool_diversification"]),
    ("Estrategia internacional", "International strategy", ["tool_intl_matrix"]),
    ("Modelo de negocio, digital, sostenibilidad", "Business model, digital, sustainability",
     ["tool_platform", "tool_dbm", "tool_esg", "tool_circular", "tool_lean_cycle"]),
    ("Implantación y control", "Implementation and control", ["tool_hire_to_retire", "tool_7s", "tool_bsc"]),
]

# the full name over a tool whose name is an acronym (Daniel): on its slide, above the name, and as the note of its node on the
# tools map; the initials stay capitalised where they spell the acronym
FULL = {
    "tool_pestel": ("Político, Económico, Social, Tecnológico, Ecológico y Legal",
                    "Political, Economic, Social, Technological, Environmental and Legal"),
    "tool_vrio": ("Valioso, Raro, Inimitable y Organizado", "Valuable, Rare, Inimitable and Organised"),
    "tool_swot": ("Debilidades, Amenazas, Fortalezas y Oportunidades", "Strengths, Weaknesses, Opportunities and Threats"),
    "tool_bcg": ("Matriz de crecimiento y cuota del Boston Consulting Group", "Boston Consulting Group growth-share matrix"),
    "tool_ge": ("Matriz de nueve celdas de McKinsey y General Electric (GE)", "McKinsey and General Electric (GE) nine-cell matrix"),
    "tool_adl": ("Matriz del ciclo de vida de Arthur D. Little", "Arthur D. Little life-cycle matrix"),
    "tool_esg": ("Criterios ambientales, sociales y de gobernanza", "Environmental, Social and Governance criteria"),
    "tool_dbm": ("Modelo de negocio digital del Massachusetts Institute of Technology (MIT) y Harvard",
                 "Massachusetts Institute of Technology (MIT) and Harvard digital business model"),
    "tool_hire_to_retire": ("Ciclo de recursos humanos, de la contratación a la salida", ""),
    "tool_7s": ("Estrategia, estructura, sistemas, valores compartidos, estilo, personal y habilidades",
                "Strategy, Structure, Systems, Shared values, Style, Staff and Skills"),
}

# one line under each slide's name: what the tool does (paraphrased), by figure function
SUB = {}
