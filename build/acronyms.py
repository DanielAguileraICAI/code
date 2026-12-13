"""One glossary of acronyms, and the line under each figure that spells out the ones it shows.

    line(text, lang) -> '<p class="fig-acr">Acronyms: <b>KPI</b>, key performance indicator; ...</p>' or ""

text is the figure's visible text (its title and its <svg>, tags and entities allowed). An acronym matches as a
whole token, also in the plural (KPIs, OKRs, SDGs, APIs), and is listed once, in order of first appearance.
Only real abbreviations of terms go here: not company, brand or product names, currencies, Roman numerals,
countries, units, or the letter codes a figure explains in place (R0-R9, T1-T8, SO/ST/WO/WT, KR1-KR3 ...).
"""
import html
import re

LEAD = {"en": "Acronyms", "es": "Siglas"}

GLOSS = {
    "en": {
        # goals, plans and measures
        "SMART": "specific, measurable, achievable, realistic, time-bound",
        "FAST": "frequently discussed, ambitious, specific, transparent",
        "OKR": "objectives and key results",
        "KR": "key result",
        "KPI": "key performance indicator",
        "BSC": "balanced scorecard",
        "CMI": "cuadro de mando integral, Spanish for balanced scorecard",
        "MBO": "management buy-out",
        "APO": "administración por objetivos, Spanish for management by objectives",
        "BARS": "behaviourally anchored rating scale",
        "MECE": "mutually exclusive, collectively exhaustive",
        "MVP": "minimum viable product",
        # analysis frameworks
        "SWOT": "strengths, weaknesses, opportunities, threats",
        "DAFO": "Spanish for SWOT: debilidades, amenazas, fortalezas, oportunidades",
        "PESTEL": "political, economic, social, technological, environmental, legal",
        "VRIO": "valuable, rare, inimitable, organised",
        "7S": "McKinsey's seven S: strategy, structure, systems, shared values, style, staff, skills",
        "BCG": "Boston Consulting Group",
        "GE": "General Electric",
        "ADL": "Arthur D. Little",
        "ERRC": "eliminate, reduce, raise, create",
        "CAGE": "cultural, administrative, geographic, economic",
        "ADDING": "adding volume, decreasing costs, differentiating, improving industry attractiveness, normalising risk, generating knowledge",
        "RATs": "relevant, appropriable, transferable",
        "CATs": "complementary, appropriable, transferable",
        "MIT": "Massachusetts Institute of Technology",
        "CISR": "Center for Information Systems Research",
        "DBM": "digital business models",
        "TAM": "total addressable market",
        "SAM": "serviceable available market",
        "SOM": "serviceable obtainable market",
        "CAGR": "compound annual growth rate",
        "TCAC": "tasa de crecimiento anual compuesta, Spanish for CAGR",
        "CR4": "four-firm concentration ratio",
        "HHI": "Herfindahl-Hirschman index",
        "ACSI": "American Customer Satisfaction Index",
        "NPS": "net promoter score",
        # sustainability
        "ESG": "environmental, social, governance",
        "SDG": "Sustainable Development Goal",
        "LCA": "life-cycle assessment",
        "MIPS": "material input per service unit",
        # money
        "PV": "present value",
        "NPV": "net present value",
        "IRR": "internal rate of return",
        "CF": "cash flow",
        "DOL": "degree of operating leverage",
        "P&L": "profit and loss account",
        "EBIT": "earnings before interest and taxes",
        "EBITDA": "earnings before interest, taxes, depreciation and amortisation",
        "D&A": "depreciation and amortisation",
        "G&A": "general and administrative expenses",
        "SG&A": "selling, general and administrative expenses",
        "ROE": "return on equity",
        "ROA": "return on assets",
        "ROI": "return on investment",
        "CAC": "customer acquisition cost",
        "LTV": "customer lifetime value",
        "ARPU": "average revenue per user",
        "IPO": "initial public offering",
        "M&A": "mergers and acquisitions",
        "JV": "joint venture",
        "PPP": "public-private partnership",
        "FX": "foreign exchange",
        "GDP": "gross domestic product",
        # business models and functions
        "B2B": "business to business",
        "B2C": "business to consumer",
        "B2B2C": "business to business to consumer",
        "D2C": "direct to consumer",
        "API": "application programming interface",
        "IP": "intellectual property",
        "R&D": "research and development",
        "IT": "information technology",
        "HR": "human resources",
        "CEO": "chief executive officer",
        "HQ": "headquarters",
        "WTP": "willingness to pay",
        "OEE": "overall equipment effectiveness",
        # industries
        "OEM": "original equipment manufacturer",
        "RFID": "radio-frequency identification",
        "OTIF": "on time in full",
        "3PL": "third-party logistics",
        "CPM": "cost per thousand impressions",
        "GMP": "good manufacturing practice",
        "mRNA": "messenger ribonucleic acid",
        "GC": "general contractor",
        "CASK": "cost per available seat-kilometre",
        "RASK": "revenue per available seat-kilometre",
        "NII": "net interest income",
        "NIM": "net interest margin",
        "CET1": "common equity tier 1 capital",
        "UPI": "Unified Payments Interface, India's instant payments",
        "USMCA": "United States-Mexico-Canada Agreement",
        "ASEAN": "Association of Southeast Asian Nations",
    },
    "es": {
        # objetivos, planes y medidas
        "SMART": "específico, medible, alcanzable, realista, con plazo (time-bound)",
        "FAST": "tratado a menudo (frequently discussed), ambicioso, específico, transparente",
        "OKR": "objetivos y resultados clave",
        "KR": "resultado clave (key result)",
        "KPI": "indicador clave de rendimiento",
        "CMI": "cuadro de mando integral",
        "BSC": "balanced scorecard, el cuadro de mando integral",
        "MBO": "compra de la empresa por sus directivos (management buy-out)",
        "APO": "administración por objetivos",
        "BARS": "escala de valoración anclada en conductas",
        "MECE": "mutuamente excluyentes, colectivamente exhaustivos",
        "MVP": "producto mínimo viable",
        # marcos de análisis
        "DAFO": "debilidades, amenazas, fortalezas, oportunidades",
        "SWOT": "DAFO en inglés: fortalezas, debilidades, oportunidades, amenazas",
        "PESTEL": "político, económico, social, tecnológico, ecológico, legal",
        "VRIO": "valioso, raro, inimitable, organización",
        "7S": "las siete S de McKinsey: estrategia, estructura, sistemas, valores compartidos, estilo, personal, habilidades",
        "BCG": "Boston Consulting Group",
        "GE": "General Electric",
        "ADL": "Arthur D. Little",
        "ERRC": "eliminar, reducir, incrementar (raise), crear",
        "CAGE": "cultural, administrativa, geográfica, económica",
        "ADDING": "aumentar el volumen, disminuir costes, diferenciar, mejorar el atractivo de la industria, normalizar el riesgo, generar conocimiento",
        "RATs": "relevantes, apropiables, transferibles",
        "CATs": "complementarios, apropiables, transferibles",
        "MIT": "Instituto Tecnológico de Massachusetts",
        "CISR": "Center for Information Systems Research, su centro de sistemas de información",
        "DBM": "modelos de negocio digitales (digital business models)",
        "TAM": "mercado total (total addressable market)",
        "SAM": "mercado que podemos atender (serviceable available market)",
        "SOM": "mercado que podemos ganar (serviceable obtainable market)",
        "TCAC": "tasa de crecimiento anual compuesta",
        "CAGR": "tasa de crecimiento anual compuesta, en inglés",
        "CR4": "cuota conjunta de las cuatro mayores empresas",
        "HHI": "índice de Herfindahl-Hirschman",
        "IHH": "índice de Herfindahl-Hirschman",
        "ACSI": "índice estadounidense de satisfacción del cliente",
        "NPS": "índice de recomendación neta (net promoter score)",
        # sostenibilidad
        "ASG": "ambiental, social y de gobernanza",
        "ESG": "ASG en inglés: ambiental, social y de gobernanza",
        "ODS": "Objetivo de Desarrollo Sostenible",
        "ACV": "análisis del ciclo de vida",
        "MIPS": "material por unidad de servicio (material input per service unit)",
        # dinero
        "VA": "valor actual",
        "VAN": "valor actual neto",
        "TIR": "tasa interna de rentabilidad",
        "FC": "flujo de caja",
        "GAO": "grado de apalancamiento operativo",
        "EBIT": "beneficio antes de intereses e impuestos",
        "EBITDA": "beneficio antes de intereses, impuestos, depreciaciones y amortizaciones",
        "D&A": "depreciaciones y amortizaciones",
        "G&A": "gastos generales y de administración",
        "SG&A": "gastos de venta, generales y de administración",
        "P&L": "cuenta de pérdidas y ganancias",
        "ROE": "rentabilidad sobre fondos propios",
        "ROA": "rentabilidad sobre activos",
        "ROI": "rentabilidad de la inversión",
        "CAC": "coste de adquisición de cliente",
        "LTV": "valor del cliente a lo largo de su vida (lifetime value)",
        "ARPU": "ingreso medio por usuario",
        "OPV": "oferta pública de venta",
        "M&A": "fusiones y adquisiciones (mergers and acquisitions)",
        "JV": "empresa conjunta (joint venture)",
        "CPP": "colaboración público-privada",
        "PIB": "producto interior bruto",
        # modelos de negocio y funciones
        "B2B": "de empresa a empresa (business to business)",
        "B2C": "de empresa a consumidor (business to consumer)",
        "B2B2C": "de empresa a empresa a consumidor (business to business to consumer)",
        "D2C": "venta directa al consumidor (direct to consumer)",
        "API": "interfaz de programación de aplicaciones",
        "PI": "propiedad intelectual",
        "I+D+i": "investigación, desarrollo e innovación",
        "I+D": "investigación y desarrollo",
        "TI": "tecnologías de la información",
        "RR. HH.": "recursos humanos",
        "CEO": "consejero delegado (chief executive officer)",
        "HQ": "sede central (headquarters)",
        "DAP": "disposición a pagar",
        "OEE": "eficiencia global de los equipos (overall equipment effectiveness)",
        # sectores
        "OEM": "fabricante de equipo original (original equipment manufacturer)",
        "RFID": "identificación por radiofrecuencia",
        "OTIF": "a tiempo y completo (on time in full)",
        "3PL": "operador logístico externo (third-party logistics)",
        "CPM": "coste por mil impresiones",
        "GMP": "buenas prácticas de fabricación (good manufacturing practice)",
        "ARNm": "ácido ribonucleico mensajero",
        "CASK": "coste por asiento-kilómetro ofertado",
        "RASK": "ingreso por asiento-kilómetro ofertado",
        "NII": "margen de intereses (net interest income)",
        "NIM": "margen de intereses sobre activos (net interest margin)",
        "CET1": "capital ordinario de nivel 1 (common equity tier 1)",
        "UPI": "Unified Payments Interface, los pagos instantáneos de la India",
        "T-MEC": "Tratado entre México, Estados Unidos y Canadá",
        "ASEAN": "Asociación de Naciones del Sudeste Asiático",
    },
}

# Acronyms whose meaning depends on the figure: the first rule whose pattern is in the same figure wins;
# None means the letters are a name there, not an acronym (FX is also Fox's TV channel).
CONTEXT = {
    "MBO": [(r"\b(?:APO|BARS)\b", {"en": "management by objectives",
                                   "es": "dirección por objetivos (management by objectives)"})],
    "API": [(r"[Ee]xcipient", {"en": "active pharmaceutical ingredient", "es": "principio activo farmacéutico"})],
    "FX": [(r"\bFox\b|Nat Geo", None)],
}

_RX = {}


def _rx(lang):
    """One regex per edition: every key as a whole token, longest first, with an optional plural s."""
    if lang not in _RX:
        keys = sorted(GLOSS[lang], key=len, reverse=True)
        alt = "|".join(re.escape(k) + ("" if k.endswith("s") or not k[-1].isupper() else "(?:s)?") for k in keys)
        _RX[lang] = re.compile(r"(?<![\w&+])(%s)(?![\w&+])" % alt)
    return _RX[lang]


def plain(text):
    """The visible text of a figure: styles dropped, tags turned into spaces, entities unescaped."""
    t = re.sub(r"<style[\s\S]*?</style>", " ", text or "")
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t))


def find(text, lang):
    """[(acronym, expansion)] in order of first appearance."""
    g, t = GLOSS[lang], plain(text)
    out, seen = [], set()
    for m in _rx(lang).finditer(t):
        k = m.group(1)
        if k not in g:   # a plural: KPIs -> KPI
            k = k[:-1]
        if k in seen:
            continue
        seen.add(k)
        x = g[k]
        for pat, alt in CONTEXT.get(k, []):
            if re.search(pat, t):
                x = alt if alt is None else alt[lang]
                break
        if x and x.lower() not in t.lower():   # the drawing already spells it out: once is enough
            out.append((k, x))
    return out


def line(text, lang, seen=None):
    """The figure's acronym line, or "" when it shows none. `seen`: acronyms already spelled out in this view;
    they are skipped and the new ones added (each acronym is explained once per view)."""
    xs = find(text, lang)
    if seen is not None:
        xs = [(k, x) for k, x in xs if k not in seen]
        seen.update(k for k, _ in xs)
    if not xs:
        return ""
    return '<p class="fig-acr">%s: %s</p>' % (LEAD[lang], "; ".join(
        "<b>%s</b>, %s" % (html.escape(k, quote=False), html.escape(x, quote=False)) for k, x in xs))
