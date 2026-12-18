"""Build index.html for the CODE study page.

    python3 build/build.py            -> ../index.html (one self-contained file)
    python3 build/build.py --only u03 -> preview of one unit (and no cases) in /tmp-like path given by --out

Content lives in build/content/uNN.py (theory units) and build/cases/*.py (case bank).
Layout, CSS and scripts are the Deep Learning page's, so both pages look the same.
"""
import argparse
import glob
import html
import importlib.util
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

LANG = "en"
UI = {
    "en": dict(
        title="CODE", full="Creación, Organización y Dirección de Empresas", doc_title="CODE: Creación, Organización y Dirección de Empresas", unit="Unit", intro="Introduction", keywords="Key words",
        how_h="How to use it", how_out="What you get", how_trap="Common mistake", tema="Topic", tex_h="Worked examples:", tex_show="See example", tex_hide="Hide example", tex_case="Applied to the case", tex_step="%d examples in the theory", tex_unit="Example %d, unit %d", glance="Unit %d at a glance", exs="Worked examples", exs_title="Worked examples: Unit %d",
        fold_how="How it works", fold_ex="Example", fold_exam="In the exam", trap="Exam trap", pts_h="The theory", pts_open="Open all", pts_close="Close all", case_h="Applied to the case: %s", case_ex="Example",
        sm_h="Summary",
        sm_sheet="The study sheet", sm_cards="Unit by unit",
        open_step="Open the full step", toc="Contents", show_steps="Show all steps", cases="Cases", choose="Set up a run", progress="Your progress",
        course="Course material", new="New case", st="Case statement and exhibits", ax="Exhibits", t_single="single", t_multi="multiple", t_open="open",
        q="Q", sheet_badge="Study sheet", fin_toc="Final simulation",
        p_h="Exam cases: questions and model answers",
        p_lede=("The CODE final exam is a <b>business case</b> with reasoning questions on the course tools and a few theory questions. "
                "Here are %d cases (%d from the course material and %d new ones written in the same style), %d questions in all, "
                "plus %d choice questions generated from the course study sheet. Every open question has a <b>model answer</b>: "
                "structure, analysis with the case numbers and a recommendation."),
        rules=("Scoring. <b>Open questions</b>: write your answer, then mark yourself against the model answer (full, half or none of the points) "
               "the way the teacher would: clear structure, the right course tool applied properly, numbers from the case and a concrete recommendation. "
               "<b>Select one</b>: right = full points, wrong or blank = 0. <b>Select one or more</b>: (right ticks − wrong ticks) / number of right options, never below 0."),
        rb_aria="Run controls", rb_q="Question", rb_of="of", rb_ans="answered", rb_exit="Exit run", rb_submit="Submit run", grid_aria="Questions in this run",
        views="Theory|Framework|Summary|Practice", remember="Remember.", hide_toc="Hide contents",
        fw_h="Framework: every way to analyse a case, on one map",
        fw_q="Search the map", fw_of="of", fw_none="no match", fw_open="Open the theory step",
        fw_btns="Zoom out|Zoom in|Fit|Expand all|Collapse", fw_maps="Case analysis|Topics|Case tools", fw_maps_l="Map", fw_tools_root="Case tools", fw_tools_note="", sm_tools="Case tools", land_tools_k="Case tools", land_tools_h="Case tools", land_tools_go="Open the case tools →", land_tools_b="%d frameworks to analyse a case",
        fw_go="↗ section", fw_unit_root="The course, unit by unit",
        fw_prev_h="One framework to rule them all", fw_prev_sub="",
        fw_prev_btn="Open the map →",
        land_nav="Start here", land_fw="Framework", land_theory="Theory, unit by unit", land_ap="Notes", land_ap_h="All the theory, unit by unit", land_ap_t="%d units and %d steps", land_ap_go="Read the notes →", land_sm_tools="case tools", land_sm_cards="cards",
        land_sheet="Study sheet", land_sheet_h="The course study sheet", land_sheet_t="%d concepts", land_sheet_go="Open the study sheet →",
        land_sm_h="One card per step", land_sm_go="Open the summary →",
        land_qz_h="Case questions", land_qz_t=("Three ways to practise: <b>Study</b> checks each answer, <b>Exam</b> gives the key after you submit, "
            "and the <b>Final simulation</b> is one full case against the clock, like the exam. "
            '<span class="lc-fin" data-go="final">Go to the final simulation →</span>'), land_qz_cases="cases", land_qz_qs="questions", land_qz_units="units", land_qz_go="Start practising →",
        desc="Study page for the CODE exam (business strategy): diagram-first theory, summary and cases with model answers.",
    ),
    "es": dict(
        title="CODE", full="Creación, Organización y Dirección de Empresas", doc_title="CODE: Creación, Organización y Dirección de Empresas", unit="Unidad", intro="Introducción", keywords="Palabras clave",
        how_h="Cómo se usa", how_out="Qué te da", how_trap="Error típico", tema="Tema", tex_h="Ejemplos resueltos:", tex_show="Ver ejemplo", tex_hide="Ocultar ejemplo", tex_case="Aplicado al caso", tex_step="%d ejemplos en la teoría", tex_unit="Ejemplo %d, unidad %d", glance="Unidad %d de un vistazo", exs="Ejemplos resueltos", exs_title="Ejemplos resueltos: unidad %d",
        fold_how="Cómo funciona", fold_ex="Ejemplo", fold_exam="En el examen", trap="Trampa de examen", pts_h="La teoría", pts_open="Abrir todo", pts_close="Cerrar todo", case_h="Aplicado al caso: %s", case_ex="Ejemplo",
        sm_h="Resumen",
        sm_sheet="La ficha de estudio", sm_cards="Unidad a unidad",
        open_step="Abrir el paso completo", toc="Índice", show_steps="Mostrar todos los pasos", cases="Casos", choose="Preparar una tanda", progress="Tu progreso",
        course="Material del curso", new="Caso nuevo", st="Enunciado y anexos", ax="Anexos", t_single="una opción", t_multi="varias opciones", t_open="abierta",
        q="P", sheet_badge="Ficha de estudio", fin_toc="Simulacro final",
        p_h="Casos de examen: preguntas y respuestas modelo",
        p_lede=("El examen final de CODE es un <b>caso práctico</b> con preguntas de razonamiento sobre la asignatura y alguna pregunta teórica. "
                "Aquí tienes %d casos (%d del material del curso y %d nuevos escritos en el mismo estilo), %d preguntas en total, "
                "más %d preguntas tipo test generadas a partir de la ficha de estudio. Cada pregunta abierta tiene una <b>respuesta modelo</b>: "
                "estructura, análisis con los números del caso y recomendación."),
        rules=("Corrección. <b>Preguntas abiertas</b>: escribe tu respuesta y puntúate frente a la respuesta modelo (todos, la mitad o ninguno de los puntos) "
               "como lo haría el profesor: estructura clara, herramienta bien aplicada, números del caso y una recomendación concreta. "
               "<b>Una opción</b>: acierto = puntos completos, fallo o en blanco = 0. <b>Varias opciones</b>: (marcas correctas − marcas incorrectas) / número de opciones correctas, nunca por debajo de 0."),
        rb_aria="Controles de la tanda", rb_q="Pregunta", rb_of="de", rb_ans="respondidas", rb_exit="Salir", rb_submit="Entregar", grid_aria="Preguntas de esta tanda",
        views="Teoría|Marco|Resumen|Práctica", remember="Recuerda.", hide_toc="Ocultar índice",
        fw_h="Marco: todas las formas de analizar un caso, en un mapa",
        fw_q="Buscar en el mapa", fw_of="de", fw_none="sin resultados", fw_open="Abrir el paso de teoría",
        fw_btns="Alejar|Acercar|Encajar|Abrir todo|Plegar", fw_maps="Análisis del caso|Temas|Herramientas", fw_maps_l="Mapa", fw_tools_root="Herramientas", fw_tools_note="", sm_tools="Herramientas", land_tools_k="Herramientas", land_tools_h="Herramientas", land_tools_go="Ver las herramientas →", land_tools_b="%d marcos para analizar un caso",
        fw_go="↗ sección", fw_unit_root="El curso, unidad a unidad",
        fw_prev_h="Un marco para dominarlos a todos", fw_prev_sub="",
        fw_prev_btn="Abrir el mapa →",
        land_nav="Empieza aquí", land_fw="Marco", land_theory="Teoría, unidad a unidad", land_ap="Apuntes", land_ap_h="Toda la teoría, unidad a unidad", land_ap_t="%d unidades y %d pasos", land_ap_go="Leer los apuntes →", land_sm_tools="herramientas", land_sm_cards="tarjetas",
        land_sheet="Ficha de estudio", land_sheet_h="La ficha de estudio del curso", land_sheet_t="%d conceptos", land_sheet_go="Abrir la ficha →",
        land_sm_h="Una tarjeta por paso", land_sm_go="Abrir el resumen →",
        land_qz_h="Preguntas de caso", land_qz_t=("Tres formas de practicar: <b>Estudio</b> corrige cada respuesta, <b>Examen</b> da la clave al entregar "
            "y el <b>Simulacro final</b> es un caso completo con tiempo, como el examen. "
            '<span class="lc-fin" data-go="final">Ir al simulacro final →</span>'), land_qz_cases="casos", land_qz_qs="preguntas", land_qz_units="unidades", land_qz_go="Empezar a practicar →",
        desc="Estudio para el examen de CODE (estrategia de empresa): teoría con diagramas, resumen y casos con respuesta modelo.",
    ),
}


# the intro opens in Spanish: the English root sends a first visit with no route to es/, unless English was chosen
# on the EN/ES switch (remembered in localStorage); a route (?v=...) or a hash keeps the edition asked for
LANG_JS = ("<script>(function(){try{var k='code-lang';function m(e){var a=e.target.closest&&e.target.closest('a.vs-lang');"
           "if(a)localStorage.setItem(k,a.getAttribute('hreflang'));}document.addEventListener('mousedown',m,true);"
           "document.addEventListener('click',m,true);if(document.documentElement.lang==='en'&&!location.search&&!location.hash"
           "&&localStorage.getItem(k)!=='en')location.replace(location.protocol==='file:'?'es/index.html':'es/');}catch(e){}})()</script>")


# the EN/ES pill's small flag beside its label (decorative, the label names the language): the UK flag for EN, Spain's for ES
FLAGS = {
    "en": ('<svg class="vs-flag" viewBox="0 0 60 30" width="20" height="10" aria-hidden="true" focusable="false">'
           '<rect width="60" height="30" fill="#012169"/><path d="M0 0L60 30M60 0L0 30" stroke="#fff" stroke-width="6"/>'
           '<path d="M0 0L30 15L29.1 16.8L-.9 1.8ZM30 15L60 30L60.9 28.2L30.9 13.2ZM60 0L30 15L29.1 13.2L59.1-1.8ZM30 15L0 30L.9 31.8L30.9 16.8Z" fill="#c8102e"/>'
           '<path d="M30 0v30M0 15h60" stroke="#fff" stroke-width="10"/><path d="M30 0v30M0 15h60" stroke="#c8102e" stroke-width="6"/></svg>'),
    "es": ('<svg class="vs-flag" viewBox="0 0 750 500" width="15" height="10" aria-hidden="true" focusable="false">'
           '<rect width="750" height="500" fill="#aa151b"/><rect y="125" width="750" height="250" fill="#f1bf00"/></svg>'),
}


def T(k):
    return UI[LANG][k]


def load(path):
    name = "m_" + re.sub(r"\W", "_", os.path.relpath(path, HERE))
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def esc(s):
    return html.escape(str(s), quote=True)


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


_svg_copy = [0]


def svg_copy(svg):
    """Same figure again (summary view): give its ids a fresh suffix so markers resolve."""
    _svg_copy[0] += 1
    suf = "-c%d" % _svg_copy[0]
    ids = re.findall(r'id="([^"]+)"', svg)
    for i in ids:
        svg = svg.replace('id="%s"' % i, 'id="%s%s"' % (i, suf)).replace("url(#%s)" % i, "url(#%s%s)" % (i, suf))
    return svg


def paras(x):
    if not x:
        return ""
    if isinstance(x, str):
        x = [x]
    return "".join(p if p.lstrip().startswith("<") else "<p>%s</p>" % p for p in x)


# ---------------------------------------------------------------- theory
# ---------------------------------------------------------------- theory
def unit_html(u):
    n = u.N
    out = ['<section class="part" id="u%d"><h2 class="unit-h" id="unit-%d">%s %d: %s</h2>' % (n, n, T("unit"), n, u.TITLE)]
    out.append('<div class="chapter-h ch-intro" id="ch-%d-0"><span class="cn">%d.0</span><h3 class="ch-t">%s</h3></div>' % (n, n, T("intro")))
    out.append('<div class="unit-intro">%s' % paras(u.INTRO))
    if getattr(u, "KEYWORDS", None):
        out.append(fold(T("keywords"), "<dl>%s</dl>" % "".join("<dt>%s</dt><dd>%s</dd>" % kv for kv in u.KEYWORDS)))
    out.append("</div>")
    out.append('<div class="glance"><h4>%s</h4><div class="gl-grid">' % (T("glance") % n))
    for ci, ch in enumerate(u.CHAPTERS, 1):
        out.append('<a class="gl-card" href="#ch-%d-%d"><span class="gl-t"><span class="gl-n">%d.%d</span>%s</span>%s<p class="gl-l">%s</p></a>' % (
            n, ci, n, ci, ch["title"], ch["mini"], ch["gl"]))
    out.append("</div></div>")
    for ci, ch in enumerate(u.CHAPTERS, 1):
        out.append('<div class="chapter-h" id="ch-%d-%d"><span class="cn">%d.%d</span><h3 class="ch-t">%s</h3>%s</div>' % (
            n, ci, n, ci, ch["title"], "<p>%s</p>" % ch["lead"] if ch.get("lead") else ""))
        for si, st in enumerate(ch["steps"], 1):
            ld = getattr(u, "LEADS", {}).get(st["id"])
            if ld:   # the step's short claim, written in the content file: it replaces the first paragraph
                kp = [st["kp"]] if isinstance(st["kp"], str) else list(st["kp"])
                st = dict(st, kp=[ld] + kp[1:])
            out.append(step_html(st, "%d.%d.%d" % (n, ci, si)))
    exs = getattr(u, "EXS", None)
    if exs:
        ci = len(u.CHAPTERS) + 1
        lead = getattr(u, "EXS_LEAD", "")
        out.append('<div class="chapter-h" id="ch-%d-%d"><span class="cn">%d.%d</span><h3 class="ch-t">%s</h3>%s</div>' % (
            n, ci, n, ci, T("exs"), "<p>%s</p>" % lead if lead else ""))
        out.append('<div class="step" id="u%d-ex"><h3><span class="n">%d.%d.1</span>%s</h3><div class="exs">' % (
            n, n, ci, getattr(u, "EXS_TITLE", T("exs_title") % n)))
        for k, (q, a) in enumerate(exs, 1):
            out.append(('<details class="ex" id="u%d-ex-%d">' % (n, k)) + '<summary><b>%d.</b> %s</summary><div class="ex-a">%s</div></details>' % (k, q, a))
        out.append("</div></div>")
    out.append("</section>")
    return "\n".join(out)


def extra_figs(st):
    """The step's extra slides: fig2/cap2/ft2 (older modules) and the figs list [{t, fig, cap}]."""
    out = []
    if st.get("fig2"):
        out.append({"t": st.get("ft2"), "fig": st["fig2"], "cap": st.get("cap2", ""), "side": st.get("side2")})
    for f in st.get("figs", []):
        out.append(f if isinstance(f, dict) else {"t": f[0], "fig": f[1], "cap": f[2] if len(f) > 2 else ""})
    return out


from fwmap import strip_refs
import acronyms

GLANCE = {}   # "<step>-sum": (title, svg), the one-glance summaries drawn from the map (glance.py)


_ACR_SEEN = set()   # acronyms already spelled out in the view being built: each is explained once per view


def acr_view():
    """Start a new view (theory, summary cards): its first figure showing an acronym spells it out, later ones do not."""
    _ACR_SEEN.clear()


def acr(*texts, own=False):
    """The line under a figure that spells out the acronyms its drawing and title show, the first time in this view ("" when none).
    own: a slide seen on its own (one tool slide at a time) explains all of its acronyms."""
    return acronyms.line(" ".join(x for x in texts if x), LANG, None if own else _ACR_SEEN)


# ---------------------------------------------------------------- case tools: the final-exam study sheet
import tools_sheet

_TOOLS = []


def tool_list(units=None):
    """The study sheet's tools this build has, in the sheet's order: one slide each, with its figure, theory figure id and step.
    A tool whose own figure function is missing falls back to its step's framework figure, once per step."""
    if _TOOLS or units is None:
        return _TOOLS
    steps = {st["id"]: (st, u) for u in units for ch in u.CHAPTERS for st in ch["steps"]}
    seen, own_n = set(), {}
    for tema, es, en, step, fn, kw in tools_sheet.TOOLS:
        if step not in steps:
            continue
        st, u = steps[step]
        mod = importlib.import_module("bilingual.u%02d" % int(re.match(r"u(\d+)-", step).group(1)))
        f = getattr(mod, fn, None)
        if f is None and (step in seen or not st.get("fig")):
            continue
        seen.add(step)
        if f is not None:
            own_n[step] = own_n.get(step, 0) + 1
            fid = st["id"] + ("-f1" if own_n[step] == 1 else "-t%d" % own_n[step])
        else:
            fid = st["id"] + "-f1"
        _TOOLS.append(dict(tema=tema, name=es if LANG == "es" else en, st=st, u=u, fn=fn, own=f is not None, kw=kw, fid=fid,
                           svg=f(LANG) if f is not None else st["fig"], sub=tools_sheet.SUB.get(fn, {}).get(LANG, "")))
    return _TOOLS


def tool_how(t):
    """The tool's small "how to use it" page: its question, steps, what it gives and the usual mistake (tools_howto.py)."""
    try:
        import tools_howto
    except ImportError:
        return None
    h = tools_howto.HOW.get(t["fn"], {}).get(LANG)
    return h or None


def how_html(h, exh=""):
    """The section under a tool slide: how to use it, what it gives, the usual mistake, and its worked examples."""
    return ('<section class="sm-how"><div class="how-steps"><p class="how-h">%s</p><ol>%s</ol></div><div class="how-side">'
            '<p class="how-out"><b>%s</b>%s</p><p class="how-trap"><b>%s</b>%s</p>%s</div></section>'
            % (T("how_h"), "".join("<li>%s</li>" % x for x in h["steps"]), T("how_out"), h["out"], T("how_trap"), h["trap"], exh))


def tex_bar(svg):
    """Under a tool slide whose drawing carries a worked example (its <g class="tex"> layer): one quiet button, centred, that shows
    and hides the example, and the example's source line beside it."""
    m = re.search(r'<g class="tex" data-src="([^"]*)"', svg)
    if not m:
        return ""
    return ('<div class="tex-bar"><button type="button" class="tex-b" aria-pressed="false" data-show="%s" data-hide="%s">%s</button>'
            '<span class="tex-src">%s</span></div>' % (T("tex_show"), T("tex_hide"), T("tex_show"), m.group(1)))


def tema_name(n):
    es, en = tools_sheet.TEMAS[n]
    return es if LANG == "es" else en


def tool_examples(t):
    """Links to the tool's worked examples: its step's case, the step's own examples, and the unit's examples that use it."""
    st, u, o = t["st"], t["u"], []
    c = st.get("case") or {}
    if c or any(f.get("case") for f in extra_figs(st)):
        o.append(("#%s-case" % st["id"], "%s%s" % (T("tex_case"), ": " + strip_tags(c["name"]) if c.get("name") else "")))
    if st.get("exs"):
        o.append(("#%s-exs" % st["id"], T("tex_step") % len(st["exs"])))
    rx = re.compile(t["kw"], re.I)
    for k, (q, a) in enumerate(getattr(u, "EXS", None) or [], 1):
        if rx.search(strip_tags(q)):
            o.append(("#u%d-ex-%d" % (u.N, k), T("tex_unit") % (k, u.N)))
    return o[:6]


def fig_html(fid, title, svg, cap, side=None):
    """One slide: title, the drawing, optional side notes that explain it and link it to other concepts, the acronym line, caption."""
    cap = strip_refs(cap)
    side = [strip_refs(x) for x in side] if side else side
    svg = re.sub(r"(>[^<]*<)", lambda m: strip_refs(m.group(1)), svg)   # section numbers written inside a drawing's text
    t = '<p class="fig-t">%s</p>' % title if title else ""
    if side:
        body = '<div class="fig-row"><div class="fig-svg">%s</div><ul class="fig-side%s">%s</ul></div>' % (svg, " one" if len(side) == 1 else "", "".join("<li>%s</li>" % x for x in side))
    else:
        body = svg
    return '<figure class="fig-box%s" id="%s">%s%s%s<figcaption>%s</figcaption></figure>' % (" has-side" if side else "", fid, t, body, acr(title, svg), cap)


def _no_refs(v):
    """strip_refs over every string inside a field (str, list, tuple or dict), leaving other values alone."""
    if isinstance(v, str):
        return strip_refs(v)
    if isinstance(v, (list, tuple)):
        return type(v)(_no_refs(x) for x in v)
    if isinstance(v, dict):
        return {k: (_no_refs(x) if k not in ("fig", "id") else x) for k, x in v.items()}
    return v


def _tile_of(label, tiles):
    """The schema tile a theory point belongs to: its index and colour, matched on the title."""
    def nm(x):
        return re.sub(r"[^\w]+", " ", re.sub(r"<[^>]+>", "", x).lower()).strip()
    a = nm(label)
    for i, (t, tone) in enumerate(tiles):
        b = nm(t)
        if a == b or (min(len(a), len(b)) >= 5 and (a.startswith(b) or b.startswith(a))):
            soft, stroke, _ = svgmod.TONES[tone]
            return ' data-gk="%d" style="--tc:%s;--ts:%s"' % (i, stroke, soft)
    return ""


def _gist(x):
    """First sentence of a point, as plain text, for its folded line."""
    t = re.sub(r"<[^>]+>", "", x).strip()
    m = re.search(r"(?<=[.!?:])\s+(?=[A-ZÁÉÍÓÚÑ¿¡0-9€$])", t)
    return html.escape(t[:m.start()] if m else t, quote=False)


def fold(label, body):
    """A closed fold: the label with a quiet "+" and the folded blocks."""
    return '<details class="fold"><summary>%s</summary><div class="fold-b">%s</div></details>' % (label, body) if body else ""


def step_html(st, num):
    st = dict(st, **{k: _no_refs(st[k]) for k in ("kp", "rule", "pts", "how", "trap", "sm", "case", "more") if k in st})
    o = ['<div class="step" id="%s"><h3><span class="n">%s</span>%s</h3>' % (st["id"], num, st["title"])]
    kp = [st["kp"]] if isinstance(st["kp"], str) else list(st["kp"])
    o.append('<div class="kp">%s</div>' % paras(kp[:1]))   # the claim; the other paragraphs fold
    if st.get("rule"):
        o.append('<p class="rule"><b>%s</b> %s</p>' % (T("remember"), st["rule"]))
    gl = GLANCE.get(st["id"] + "-sum")
    if gl:
        # the framework at a glance: its points only, drawn from the map so the two always agree; a click on a part opens its card below
        o.append(fig_html(st["id"] + "-sum", gl[0], gl[1], "").replace('class="fig-box', 'class="fig-box glance', 1))
    f1 = fig_html(st["id"] + "-f1", st.get("ft"), st["fig"], st.get("cap", ""), st.get("side")) if st.get("fig") else ""
    tl = [t for t in tool_list() if t["st"]["id"] == st["id"] and t["own"]]
    if tl:   # the study sheet's tools drawn from this step replace its framework figure, each under its own name
        f1 = "".join(fig_html(t["fid"], t["name"], t["svg"], st.get("cap", "") if t["fn"].startswith("fig_") else "") for t in tl)
    if not gl:
        o.append(f1)
    # ---- fold 1, how it works: the rest of the text, the theory points, the extra figures
    h = [paras(kp[1:])]
    if st.get("pts"):
        # the framework itself, one labelled point per element, with no company examples (those go in the case block)
        # each point folds: the label and its first sentence show, the full text opens on a click
        tiles = glance.PTS.get(st["id"] + "-sum", []) if gl else []
        h.append('<div class="how pts"><h4>%s<button type="button" class="pts-all" data-close="%s">%s</button></h4>%s</div>' % (
            T("pts_h"), T("pts_close"), T("pts_open"), "".join(
                '<details class="pt"%s><summary><b class="pt-l">%s</b><span class="pt-g">%s</span></summary><div class="pt-b"><p>%s</p></div></details>'
                % (_tile_of(a, tiles), a, _gist(b), b) for a, b in st["pts"])))
    if gl:
        h.append(f1)
    if st.get("how"):
        h.append('<div class="how">%s</div>' % paras(st["how"]))
    xs = list(enumerate(extra_figs(st), 2))
    for k, f in xs:
        if not f.get("case"):
            h.append(fig_html("%s-f%d" % (st["id"], k), f.get("t"), f["fig"], f.get("cap", ""), f.get("side")))
    if st.get("more"):
        h.append('<div class="more">%s</div>' % st["more"])
    o.append(fold(T("fold_how"), "".join(h)))
    # ---- fold 2, example: the company case and its figures
    cs = [(k, f) for k, f in xs if f.get("case")]
    if st.get("case") or cs:
        c = st.get("case") or {}
        e = ['<div class="case" id="%s-case"><h4 class="case-h">%s</h4>' % (st["id"], T("case_h") % c.get("name", ""))]
        if c.get("ctx"):
            e.append('<div class="case-ctx">%s</div>' % paras(c["ctx"]))
        for k, f in cs:
            e.append(fig_html("%s-f%d" % (st["id"], k), f.get("t"), f["fig"], f.get("cap", ""), f.get("side")))
        e.append("</div>")
        o.append(fold(T("fold_ex"), "".join(e)))
    # exam traps are kept in the sources but no longer shown
    if st.get("exs"):
        e = ['<div class="exs" id="%s-exs">' % st["id"]]
        for k, (q, a) in enumerate(st["exs"], 1):
            e.append('<details class="ex"><summary><b>%d.</b> %s</summary><div class="ex-a">%s</div></details>' % (k, q, a))
        e.append("</div>")
        o.append(fold(T("fold_exam"), "".join(e)))
    o.append("</div>")
    return "".join(o)


def toc_html(units, cases_toc, fw_toc=""):
    o = ['<nav class="toc" id="toc-nav" aria-label="%s"><div class="toc-tools"><button type="button" id="toc-all">%s</button></div>' % (T("toc"), T("show_steps"))]
    import playbook_render
    o.append('<div class="cheat-toc csm"><h2>%s</h2><ol>%s<li><a href="#sm-tools-h">%s</a></li><li><a href="#sm-sheet">%s</a></li>%s</ol></div>' % (T("sm_h"),
        '<li><a href="#sm-play">%s</a></li>' % playbook_render.UI[LANG]["h"] if playbook_render.count(load) else "", T("sm_tools"), T("sm_sheet"), "".join(
        '<li><a href="#sm-u%d">%s %d: %s</a></li>' % (u.N, T("unit"), u.N, u.SHORT) for u in units)))
    o.append('<div class="cheat-toc cq"><h2>%s</h2><ol><li><a href="#qz-home" id="qz-toc-home">%s</a></li>'
             '<li><a href="#qz-home" id="qz-toc-dash">%s</a></li>%s</ol></div>' % (T("cases"), T("choose"), T("progress"), cases_toc))
    o.append(fw_toc)
    for u in units:
        n = u.N
        o.append('<h2><a class="u-link" href="#unit-%d">%s %d: %s</a></h2><ol>' % (n, T("unit"), n, u.SHORT))
        o.append('<li class="toc-ch"><a href="#ch-%d-0"><span class="cn">%d.0</span>%s</a></li>' % (n, n, T("intro")))
        for ci, ch in enumerate(u.CHAPTERS, 1):
            o.append('<li class="toc-ch"><a href="#ch-%d-%d"><span class="cn">%d.%d</span>%s</a><ol class="toc-steps">' % (
                n, ci, n, ci, ch.get("toc", strip_tags(ch["title"]))))
            for si, st in enumerate(ch["steps"], 1):
                o.append('<li><a href="#%s"><span class="sn">%d.%d.%d</span>%s</a></li>' % (st["id"], n, ci, si, strip_tags(st["title"])))
            o.append("</ol></li>")
        if getattr(u, "EXS", None):
            ci = len(u.CHAPTERS) + 1
            o.append('<li class="toc-ch"><a href="#ch-%d-%d"><span class="cn">%d.%d</span>%s</a><ol class="toc-steps"><li><a href="#u%d-ex"><span class="sn">%d.%d.1</span>%s</a></li></ol></li>' % (
                n, ci, n, ci, T("exs"), n, n, ci, strip_tags(getattr(u, "EXS_TITLE", T("exs_title") % n))))
        o.append("</ol>")
    o.append("</nav>")
    return "".join(o)


# ---------------------------------------------------------------- summary
# the case tools are the course's own frameworks (units 2-4 and 6-10): not the case method (1), the numbers (5),
# the industries (11) or the case templates (12), nor market sizing, which the course does not teach
TOOL_UNITS = {2, 3, 4, 6, 7, 8, 9, 10}
TOOLS_SKIP = {"u3-sizing"}


def is_tool(st, u):
    return u.N in TOOL_UNITS and st["id"] not in TOOLS_SKIP and st["id"] + "-sum" in GLANCE and bool(st.get("fig"))


def tools_tree(units):
    """The third map: the case tools in buckets by the kind of analysis they give (tools_sheet.BUCKETS), in the order a case uses
    them; each tool opens its slide."""
    tl = tool_list(units)
    by = {t["fn"]: t for t in tl}
    put = [f for _, _, fns in tools_sheet.BUCKETS for f in fns]
    bad = sorted(set(f for f in put if put.count(f) > 1) | set(f for f in by if f not in put))
    if bad:
        raise ValueError("tools map: each tool needs exactly one bucket: " + ", ".join(bad))
    ks = []
    for es, en, fns in tools_sheet.BUCKETS:
        kids = [dict({"t": fwmap._plain(by[f]["name"]), "g": by[f]["fid"], "a": by[f]["st"]["id"]},
                     **({"n": tools_sheet.FULL[f][LANG != "es" and 1 or 0]} if tools_sheet.FULL.get(f, ("", ""))[LANG != "es" and 1 or 0] else {}))
                for f in fns if f in by]
        if kids:
            ks.append({"t": es if LANG == "es" else en, "k": kids})
    # the first buckets on the right, the rest on the left, split where the two sides hold the most even number of tools
    n = [len(b["k"]) for b in ks]
    cut = min(range(1, len(ks)), key=lambda c: abs(sum(n[:c]) - sum(n[c:]))) if len(ks) > 1 else 1
    for b in ks[cut:]:
        b["s"] = "L"
    return {"t": T("fw_tools_root"), "k": ks, "pc": 1, "bo": 1}   # pc: each tool starts folded, its "+" shows the slide (Daniel); bo: the buckets start open


def summary_html(units):
    o = ['<section class="cheat" id="cheat-summary"><h1>%s</h1>' % T("sm_h")]
    import playbook_render
    o.append(playbook_render.html(LANG, load, {st["id"] for u in units for ch in u.CHAPTERS for st in ch["steps"]}))
    tools = tool_list(units)
    if tools:
        o.append('<h2 class="sm-cards-h" id="sm-tools-h">%s</h2><div class="sm-tools sm-show" id="sm-tools" tabindex="-1"><div class="sm-grid">' % T("sm_tools"))
        for k, t in enumerate(tools, 1):
            st = t["st"]
            sub = t["sub"] or re.sub(r"^(El marco|The framework)\s*:\s*", "", strip_tags(st.get("ft") or "")) if not t["own"] else t["sub"]
            h = tool_how(t)
            if h:
                sub = h["q"]
            sub = strip_refs(sub[:1].upper() + sub[1:]) if sub else ""
            ex = tool_examples(t)
            exh = '<p class="sm-tex"><b>%s</b>%s</p>' % (T("tex_h"), "".join('<a href="%s">%s</a>' % x for x in ex)) if ex else ""
            full = tools_sheet.FULL.get(t["fn"], ("", ""))[LANG != "es" and 1 or 0]
            o.append('<div class="sm-card tool" id="tool-%d" data-top="%s">%s<h4><span class="n">%d</span>%s<a href="#%s" title="%s">↗</a></h4>%s<div class="sm-tbody"><figure class="fig-box">%s%s</figure>%s</div>%s</div>' % (
                k, T("sm_tools"), '<p class="sm-full">%s</p>' % full if full else "", k, t["name"], t["fid"], T("open_step"),
                '<p class="sm-tsub">%s</p>' % sub if sub else "", svg_copy(t["svg"]), acr(t["name"], sub, t["svg"], own=True),
                tex_bar(t["svg"]), how_html(h, exh) if h else exh))
        o.append("</div></div>")
    o.append(sheet.html(units))
    acr_view()
    o.append('<h2 class="sm-cards-h" id="sm-cards">%s</h2>' % T("sm_cards"))
    for u in units:
        n = u.N
        o.append('<div class="sm-unit" id="sm-u%d"><h2>%s %d: %s</h2><div class="sm-grid">' % (n, T("unit"), n, u.TITLE))
        big = getattr(u, "SM_BIG", None)
        if big:
            o.append('<div class="sm-card big"><h4>%s</h4>%s<ul>%s</ul>%s</div>' % (
                big["title"], ('<figure class="fig-box">%s%s<figcaption>%s</figcaption></figure>' % (svg_copy(big["fig"]), acr(big["title"], big["fig"]), big.get("cap", ""))) if big.get("fig") else "",
                "".join("<li>%s</li>" % strip_refs(b) for b in big.get("sm", [])),
                '<p class="sm-rule">%s</p>' % big["rule"] if big.get("rule") else ""))
        for ci, ch in enumerate(u.CHAPTERS, 1):
            for si, st in enumerate(ch["steps"], 1):
                # the card shows the framework at a glance when the map draws one (the same picture as the map and the theory)
                gl = None
                fig = st.get("sm_fig") or st.get("fig")
                cap = "" if gl else strip_refs(st.get("sm_cap", st.get("cap", "")))
                smt = st.get("sm_title", strip_tags(st["title"]))
                o.append('<div class="sm-card"><h4><span class="n">%d.%d.%d</span>%s<a href="#%s" title="%s">↗</a></h4>' % (
                    n, ci, si, smt, st["id"], T("open_step")))
                if fig:
                    o.append('<figure class="fig-box%s">%s%s%s</figure>' % (" glance" if gl else "", svg_copy(fig), acr(smt, fig), "<figcaption>%s</figcaption>" % cap if cap else ""))
                o.append("<ul>%s</ul>" % "".join("<li>%s</li>" % strip_refs(b) for b in st.get("sm", [])))
                if st.get("rule"):
                    o.append('<p class="sm-rule">%s</p>' % st["rule"])
                o.append("</div>")
        o.append("</div></div>")
    o.append("</section>")
    return "\n".join(o)


# ---------------------------------------------------------------- practice
# The bank: case statements and questions as plain HTML; build/assets/code.js turns them into runs (setup, run bar,
# answer key, help, results, progress) and the final simulation. Each question carries its theory step (build/qrefs.py).
def case_head(c):
    kind = c["kind"]
    cls, lab = {"course": ("curso", T("course")), "new": ("nuevo", T("new")), "sheet": ("ficha", T("sheet_badge"))}[kind]
    badge = '<span class="case-badge %s">%s</span>' % (cls, lab)
    tops = " ".join(str(t) for t in c["top"])
    meta = c.get("meta", "")
    # the case card of the practice setup (code.js): sector, case type, briefing and key question, plus the time the meta gives
    card = dict(c.get("card") or {})
    mins = re.search(r"(\d+) (minutes|minutos|hours|horas)", strip_tags(meta))
    if mins:
        card["mins"] = str(int(mins.group(1)) * (60 if mins.group(2) in ("hours", "horas") else 1))
    cd = "".join(' data-%s="%s"' % (a, esc(card[k])) for k, a in (("sector", "sector"), ("type", "ctype"), ("brief", "brief"), ("ask", "ask"), ("mins", "mins")) if card.get(k))
    o = ['<div class="test-head" id="%s" data-top="%s" data-kind="%s"%s><h2>%s</h2><p>%s%s</p>' % (c["id"], tops, kind, cd, c["title"], badge, (" " + meta) if meta else "")]
    if c.get("source"):
        o.append('<p class="case-src">%s</p>' % c["source"])
    if c.get("context") or c.get("exhibits"):
        d = c.get("doc")
        nb = lambda x: re.sub(r"(\d) (%|€|M€)", "\\1&nbsp;\\2", x)   # a number never splits from its % or € at a line end
        if d:
            # the statement laid out like the exam's PDF: running head, title, subtitle, numbered sections, then the exhibits
            o.append('<details class="case-st"%s><summary>%s</summary><div class="case-doc"><div class="doc-run"><span>%s</span><span>%s</span></div>'
                     '<h3 class="doc-t">%s</h3>%s%s' % (
                         "" if c.get("closed") else " open", T("st"), d.get("run", ""), d.get("tag", ""), d["title"],
                         '<p class="doc-sub">%s</p>' % d["sub"] if d.get("sub") else "", nb(paras(c.get("context")))))
            if c.get("exhibits"):
                o.append('<h3 class="doc-ax">%s</h3>' % d.get("ax", T("ax")))
            for ex in c.get("exhibits", []):
                o.append('<div class="doc-ex"><h4>%s</h4>%s</div>' % (ex["title"], nb(ex["html"])))
            o.append("</div></details>")
        else:
            o.append('<details class="case-st"%s><summary>%s</summary><div class="case-body">%s' % (
                "" if c.get("closed") else " open", T("st"), paras(c.get("context"))))
            for ex in c.get("exhibits", []):
                o.append('<div class="case-ex"><h4>%s</h4>%s</div>' % (ex["title"], ex["html"]))
            o.append("</div></details>")
    o.append("</div>")
    return "".join(o)


def question_html(q, k, ref=None, key=None):
    """One question. ref = the theory step it links to (qrefs.index entry plus its id); key = a stable id for the score history."""
    pts = q["pts"]
    kind = "single" if q.get("opts") and not q.get("multiple") else ("multiple" if q.get("opts") else "open")
    tlabel = {"single": T("t_single"), "multiple": T("t_multi"), "open": T("t_open")}[kind]
    data = ' data-key="%s"' % esc(key or q.get("key", ""))
    if ref:
        data += ' data-ref="%s" data-refn="%s" data-reft="%s" data-unit="%d"' % (ref["id"], ref["num"], esc(ref["title"]), ref["unit"])
    for a in ("tool", "phase", "src"):
        if q.get(a) is not None:
            data += ' data-%s="%s"' % (a, esc(q[a]))
    o = ['<article class="q" data-pts="%.2f" data-type="%s"%s><div class="q-top"><span class="q-num">%s%d</span><span class="q-topic">%s</span><span class="type">%s</span></div>' % (
        pts, kind, data, T("q"), k, q["topic"], tlabel)]
    stem = q["stem"].strip()
    if stem.startswith(("<p", "<div", "<ul", "<ol")):
        o.append('<div class="stem">%s</div>' % stem)
    else:
        o.append('<p class="stem">%s</p>' % stem)
    if q.get("opts"):
        o.append('<ol class="opts">%s</ol>' % "".join(
            '<li class="%s"><span class="L">%s</span><span>%s</span></li>' % ("ok" if ok else "no", "ABCDEFGH"[i], t)
            for i, (t, ok) in enumerate(q["opts"])))
        o.append('<div class="why ans">%s</div>' % paras(q.get("why", "")))
    else:
        o.append('<div class="why ans model">%s</div>' % paras(q["answer"]))
    o.append("</article>")
    return "".join(o)


def practice_blocks(cases, units):
    """The cases plus the study-sheet block, each question with its theory step: [(case, [(q, k, ref, key)])]."""
    import qrefs
    import sheetquiz
    idx = qrefs.index(units, strip_tags)
    out, how = [], {}
    blocks = list(cases)
    if idx:
        blocks.append(sheetquiz.case(LANG, set(idx)))
    # a translated case links through its English original (same id, same questions in the same order):
    # the topic rules in qrefs.py match English wording
    en = {}
    if LANG != "en":
        for f in sorted(glob.glob(os.path.join(HERE, "cases", "*.py"))):
            if not os.path.basename(f).startswith("_"):
                en.update({x["id"]: x for x in load(f).CASES})
    for c in blocks:
        rows = []
        ec = en.get(c["id"])
        if ec is not None and len(ec["questions"]) != len(c["questions"]):
            raise SystemExit("case %s: %d questions in this edition, %d in English" % (c["id"], len(c["questions"]), len(ec["questions"])))
        for k, q in enumerate(c["questions"], 1):
            lq = ec["questions"][k - 1] if ec is not None else q
            sid, h = qrefs.step_for(ec or c, lq if not q.get("step") else q, idx) if idx else (None, "none")
            how[h] = how.get(h, 0) + 1
            ref = dict(idx[sid], id=sid) if sid else None
            rows.append((q, k, ref, q.get("key") or "%s|Q%d" % (c["id"], k)))
        out.append((c, rows))
    print("practice: %d questions linked to a theory step (%s)" % (sum(len(r) for _, r in out), ", ".join("%d by %s" % (n, h) for h, n in sorted(how.items()))))
    return out


def practice_html(cases, topn, units=()):
    blocks = practice_blocks(cases, units)
    n_q = sum(len(c["questions"]) for c in cases)
    n_course = sum(1 for c in cases if c["kind"] == "course")
    n_new = len(cases) - n_course
    n_sheet = sum(len(r) for c, r in blocks if c["kind"] == "sheet")
    names = {str(u.N): "%d %s" % (u.N, u.SHORT) for u in units} or topn
    o = ['<section class="cheat practice" id="cheat-quiz" data-topn="%s">' % esc(json.dumps(names, ensure_ascii=False))]
    o.append("<h1>%s</h1>" % T("p_h"))
    o.append('<p class="lede">%s</p>' % (T("p_lede") % (len(cases), n_course, n_new, n_q, n_sheet)))
    o.append('<div class="toolbar run-bar" role="group" aria-label="%s"><span class="rb-label" id="qz-label"></span><span class="rb-mode" id="qz-modetag"></span>'
             '<span class="qstat">%s <b id="qz-k">1</b> %s <b id="qz-n">0</b>, <span id="qz-ansl">%s</span> <b id="qz-ans">0</b></span>'
             '<span class="rb-break"></span><span class="rb-clocks"><span class="qtimer qq" id="qz-qtimer" hidden>20:00</span><span class="qtimer" id="qz-timer" hidden>30:00</span></span><span class="tb-right"><button type="button" class="qbtn" id="qz-readdone" hidden></button><button type="button" class="qbtn ghost" id="qz-exit">%s</button>'
             '<button type="button" class="qbtn" id="qz-submit">%s</button></span><span class="rb-prog" aria-hidden="true"><i id="qz-prog"></i></span></div>'
             '<div id="qz-home"></div><div id="fs-home"></div><div class="qgrid" id="qz-grid" aria-label="%s"></div>' % (
                 T("rb_aria"), T("rb_q"), T("rb_of"), T("rb_ans"), T("rb_exit"), T("rb_submit"), T("grid_aria")))
    o.append('<p class="qrules">%s</p>' % T("rules"))
    for c, rows in blocks:
        o.append(case_head(c))
        for q, k, ref, key in rows:
            o.append(question_html(q, k, ref, key))
    o.append("</section>")
    return "\n".join(o)


def cases_toc(cases):
    """Sidebar of the Practice view: the final simulation, then one link per case (each starts a whole-case run)."""
    return '<li><a href="#fs-home" id="qz-toc-final">%s</a></li>' % T("fin_toc") + "".join(
        '<li><a href="#%s" class="qz-case-link" data-case="%s">%s</a></li>' % (
            c["id"], c["id"], esc(c.get("toc", strip_tags(c["title"])))) for c in cases)


# ---------------------------------------------------------------- page
def welcome(full):
    """The intro: the course's full name rises letter by letter, then everything but the initials folds away to CODE."""
    o, k = [], 0
    for wi, w in enumerate(full.split(" ")):
        if wi:
            o.append('<span class="wl-m wl-x"><span class="wl-c" style="animation-delay:%.3fs">&nbsp;</span></span>' % (0.02 + 0.016 * k))
        keep = w.lower() not in ("y", "de", "and", "of")
        for ci, ch in enumerate(w):
            k += 1
            cls = "wl-k" if keep and ci == 0 else "wl-x"
            o.append('<span class="wl-m %s"><span class="wl-c" style="animation-delay:%.3fs">%s</span></span>' % (cls, 0.02 + 0.016 * (k - 1), esc(ch)))
    return '<div id="welcome" aria-hidden="true"><h1 class="wl-full" aria-label="%s">%s</h1></div>' % (esc(full), "".join(o))


def landing(units, cases, fw):
    """The four doors at the top of the page: framework, study sheet, summary, practice. The theory follows below."""
    nq = sum(len(c["questions"]) for c in cases)
    nsteps = sum(len(ch["steps"]) for u in units for ch in u.CHAPTERS)
    phases = "".join('<span class="lp"><b>%d</b><span>%s<i>%s</i></span></span>' % (n, t, q) for n, t, q, l, m in sheet.PHASES)
    tiles = "".join('<span><b>%d</b>%s</span>' % (u.N, u.SHORT) for u in units)
    o = ['<nav class="land" aria-label="%s">' % T("land_nav")]
    # the notes: the whole theory below, unit by unit
    o.append('<a class="land-c lc-ap" href="#theory-start"><span class="lc-k">%s</span><b>%s</b><span class="lc-t">%s</span>'
             '<span class="lc-units">%s</span><span class="lc-go">%s</span></a>'
             % (T("land_ap"), T("land_ap_h"), T("land_ap_t") % (len(units), nsteps), tiles, T("land_ap_go")))
    if fw:
        o.append('<a class="land-c lc-fw fw-prev" id="fw-prev" href="#cheat-frame"><span class="lc-k">%s</span><b>%s</b>'
                 '<svg id="fw-prev-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s"></svg><span class="lc-go">%s</span></a>'
                 % (T("land_fw"), T("fw_prev_h"), T("fw_h"), T("fw_prev_btn")))
    o.append('<a class="land-c lc-sheet" href="#sm-sheet"><span class="lc-k">%s</span><b>%s</b><span class="lc-t">%s</span>'
             '<span class="lc-phases">%s</span><span class="lc-go">%s</span></a>'
             % (T("land_sheet"), T("land_sheet_h"), T("land_sheet_t") % sheet.plain_count(), phases, T("land_sheet_go")))
    # no "Resumen" card here (Daniel): its tools and study sheet have their own cards; the view stays in the top switch
    o.append('<a class="land-c lc-qz" href="#qz-home"><span class="lc-k">%s</span><b>%s</b><span class="lc-t">%s</span>'
             '<span class="lc-stats"><span><b>%d</b>%s</span><span><b>%d</b>%s</span><span><b>%d</b>%s</span></span><span class="lc-go">%s</span></a>'
             % (T("views").split("|")[3], T("land_qz_h"), T("land_qz_t"), len(cases), T("land_qz_cases"), nq, T("land_qz_qs"), len(units), T("land_qz_units"), T("land_qz_go")))
    if GLANCE:
        pick = [g for g in ("u3-pestel", "u3-five-forces", "u4-value-chain", "u4-swot", "u4-bcg", "u7-ansoff", "u9-matrix", "u10-bsc") if g in glance.MINI]
        o.append('<a class="land-c lc-tools" href="#sm-tools-h"><span class="lc-k">%s</span><b>%s</b>'
                 '<span class="lc-minis">%s</span><span class="lc-go">%s</span></a>' % (
                     T("land_tools_h"), T("land_tools_b") % len(tool_list()),
                     "".join('<span class="lc-mini"><span class="lc-mf">%s</span><span class="lc-mt">%s</span></span>'
                             % (svg_copy(glance.MINI[g]), fwmap._plain(next((t["name"] for t in tool_list() if t["st"]["id"] == g), glance.TOOLS[g]["t"]))) for g in pick), T("land_tools_go")))
    o.append("</nav>")
    return "".join(o)


# visit counting on the live site (GoatCounter, no cookies, no banner); count.js skips localhost, and on a file:// test build
# the protocol-relative script does not load at all
GOATCOUNTER = '<script data-goatcounter="https://danielaguilera.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'


def page(units, cases, home_html="", lang_link="", fw=None, ufw=None):
    A = os.path.join(HERE, "assets")
    css = open(os.path.join(A, "dl.css"), encoding="utf-8").read()
    css2 = open(os.path.join(A, "code.css"), encoding="utf-8").read()
    js = open(os.path.join(A, "app.js" if LANG == "en" else "app_%s.js" % LANG), encoding="utf-8").read()
    js_extra = open(os.path.join(A, "code.js"), encoding="utf-8").read()
    js_map = open(os.path.join(A, "mindmap.js"), encoding="utf-8").read()
    used = sorted({str(t) for c in cases for t in c["top"]}, key=int)
    topn = {str(u.N): "%d %s" % (u.N, u.SHORT) for u in units if str(u.N) in used}
    v1, v4, v2, v3 = T("views").split("|")
    head = ('<!doctype html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            '<title>%s</title><meta name="description" content="%s">'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap">'
            '<style>%s</style><style>%s</style></head>' % (LANG, T("doc_title"), T("desc"), css, css2))
    body = ['<body>', welcome(T("full")),
            '<div id="view-switch" role="group" aria-label="View"><button type="button" data-view="key" data-f="theory" aria-pressed="true">%s</button>'
            '<button type="button" data-view="frame" aria-pressed="false">%s</button>'
            '<button type="button" data-view="summary" aria-pressed="false">%s</button><button type="button" data-view="quiz" aria-pressed="false">%s</button>%s</div>' % (v1, v4, v2, v3, lang_link),
            '<button id="toc-toggle" type="button" aria-controls="toc-nav" aria-expanded="true" aria-label="%s" title="%s (C)">'
            '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><line x1="9" y1="4.5" x2="9" y2="19.5"/></svg></button>' % (T("hide_toc"), T("hide_toc")),
            '<div class="wrap">', toc_html(units, cases_toc(cases)), "<main>",
            practice_html(cases, topn, units) if cases else "", fwmap.section(fw, ufw, T, tools_tree(units)) if fw else "", summary_html(units),
            '<h1 id="dl-title">%s</h1><p class="dl-full">%s</p>' % (T("title"), T("full")), landing(units, cases, fw), home_html,
            '<h2 class="land-theory" id="theory-start">%s</h2>' % T("land_theory")]
    for u in units:
        if u is units[0]:
            acr_view()
        body.append(unit_html(u))
    body += ["</main></div>", "<script>%s</script>" % js, "<script>%s</script>" % js_extra, ("<script>%s</script>" % js_map) if fw else "", GOATCOUNTER, "</body></html>"]
    return head + "\n".join(body)


def _dir(kind):
    """content_es / cases_es when they exist; otherwise the English sources (the UI is still translated)."""
    d = kind if LANG == "en" else "%s_%s" % (kind, LANG)
    return d if os.path.isdir(os.path.join(HERE, d)) else kind


def _files(kind, pattern):
    """The source files of one kind: in a translated build, each file from content_xx / cases_xx when that
    translation exists, otherwise the English file (so a half-translated edition still builds)."""
    out = {os.path.basename(f): f for f in glob.glob(os.path.join(HERE, kind, pattern))}
    if LANG != "en":
        out.update({os.path.basename(f): f for f in glob.glob(os.path.join(HERE, "%s_%s" % (kind, LANG), pattern))})
    return [out[k] for k in sorted(out)]


def load_units(only=None):
    us = []
    for f in _files("content", "u[0-9][0-9].py"):
        if only and os.path.basename(f)[:-3] not in only:
            continue
        us.append(load(f))
    us.sort(key=lambda u: u.N)
    return us


def load_cases(only=None):
    cs = []
    for f in _files("cases", "*.py"):
        base = os.path.basename(f)[:-3]
        if base.startswith("_") or (only is not None and base not in only):
            continue
        cs.extend(load(f).CASES)
    cs.sort(key=lambda c: ({"course": 0, "new": 1}[c["kind"]], c.get("order", 50), c["id"]))
    return cs


def main():
    global LANG
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", nargs="*", help="unit/case module names to include, e.g. u03 cases_a")
    ap.add_argument("--lang", default="en", choices=sorted(UI))
    ap.add_argument("--out")
    a = ap.parse_args()
    LANG = a.lang
    out = a.out or os.path.join(ROOT, "index.html" if LANG == "en" else os.path.join(LANG, "index.html"))
    only = set(a.only) if a.only else None
    units = load_units(only)
    cases = load_cases(only)
    home = ""
    hp = os.path.join(HERE, _dir("content"), "home.py")
    if os.path.exists(hp) and not only:
        home = load(hp).HTML
    sys.path.insert(0, HERE)
    import fwmap
    import sheet
    sheet.use(LANG)
    globals()["fwmap"] = fwmap
    globals()["sheet"] = sheet
    fw = fwmap.parse(LANG)
    import glance
    import svg as svgmod
    globals()["glance"] = glance
    globals()["svgmod"] = svgmod
    GLANCE.update(glance.collect(fw, LANG))
    tool_list(units)
    ids = {st["id"] for u in units for ch in u.CHAPTERS for st in ch["steps"]}
    ids |= {g for g in GLANCE if g[:-4] in ids}
    ids |= {"%s-f%d" % (st["id"], k) for u in units for ch in u.CHAPTERS for st in ch["steps"] for k in range(1, 1 + (1 if st.get("fig") else 0) + (1 if st.get("fig2") else 0) + len(st.get("figs", [])))}
    ids |= {t["fid"] for t in tool_list()}
    lk = fwmap.links(fw)
    miss = sorted({g for g in lk if g not in ids})
    ufw = fwmap.unit_tree(units, T)
    print("framework: %d nodes, %d diagram links, %d to steps not in this build%s; unit map: %d nodes" % (
        fwmap.count(fw), len(lk), len(miss), (": " + " ".join(miss)) if miss and not only else "", fwmap.count(ufw)))
    if miss and not only:
        raise SystemExit("framework: the map links slides that do not exist: " + " ".join(miss))
    if fw.get("dups"):
        raise SystemExit("framework: a slide is linked more than once (each picture appears once on the map): " + "; ".join("%s (%s)" % (g, ", ".join(w)) for g, w in sorted(fw["dups"].items())))
    # EN/ES pill at the end of the view switch: the English page lives at the root, the Spanish one in es/.
    # These relative hrefs work on file://; on http(s) code.js rewrites them to keep the current view and hash.
    other = "es" if LANG == "en" else "en"
    # the pill shows the page's own language; on hover or focus it turns to the other one, which a click opens (Daniel)
    lang_link = ('<a class="vs-lang" href="%s" hreflang="%s" aria-label="%s" title="%s">'
                 '<span class="vs-cur" aria-hidden="true">%s%s</span><span class="vs-oth" lang="%s" aria-hidden="true">%s%s</span></a>') % (
        "es/index.html" if LANG == "en" else "../index.html", other,
        "Versión en español" if other == "es" else "English version", "Versión en español" if other == "es" else "English version",
        FLAGS[LANG], LANG.upper(), other, FLAGS[other], other.upper())
    h = page(units, cases, home, lang_link=lang_link, fw=fw, ufw=ufw)
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + LANG_JS, 1)
    # section numbers mean nothing to a reader: a last pass over every visible text (scripts and styles left alone)
    parts = re.split(r"(<script[\s\S]*?</script>|<style[\s\S]*?</style>)", h)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r">([^<]+)<", lambda m: ">" + strip_refs(m.group(1)) + "<", parts[i])
    h = "".join(parts)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(h)
    print("wrote %s: %d KB, %d units, %d cases, %d questions" % (
        out, len(h.encode()) // 1024, len(units), len(cases), sum(len(c["questions"]) for c in cases)))


if __name__ == "__main__":
    main()
