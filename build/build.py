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
        title="Business Strategy", doc_title="CODE: business strategy", unit="Unit", intro="Introduction", keywords="Key words",
        glance="Unit %d at a glance: one picture per chapter", exs="Worked examples", exs_title="Worked examples: Unit %d",
        exs_lead="Mini cases with numbers, as in the exam: think of your answer, then open it.", trap="Exam trap",
        sm_h="Summary", sm_sub="The short version for the exam: one card per theory step with its diagram, what to say in the case and the rule to remember. Click ↗ to open the full step.",
        open_step="Open the full step", toc="Contents", show_steps="Show all steps", cases="Cases", choose="Choose a case", progress="Your progress",
        course="Course material", new="New case", st="Case statement and exhibits", t_single="single", t_multi="multiple", t_open="open",
        q="Q", all_cases="All cases", all_course="All course material", all_new="All new cases", pre_course="Course: ", pre_new="New: ",
        p_h="Exam cases: questions and model answers",
        p_lede=("The CODE final exam is a <b>business case</b> with reasoning questions on the course tools and a few theory questions. "
                "Here are %d cases (%d from the course material and %d new ones written in the same style), %d questions in all. "
                "Every open question has a <b>model answer</b>: structure, analysis with the case numbers and a recommendation. "
                "<b>Study</b> checks one question at a time; <b>Exam</b> runs the timer you pick and grades at the end. Every run is saved in this browser."),
        rules=("Scoring: <b>open questions</b>, write your answer, open the model answer and mark yourself (full, half or missed) the way the teacher would: "
               "clear structure, the right course tool applied properly, numbers from the case and a concrete recommendation. <b>Multiple choice</b>: right = full points, wrong = 0."),
        tb_mode="Study|Exam", tb_none="No timer", tb_score="Score", tb_ans="answered", tb_of="of", tb_home="← All cases", tb_grade="Grade all", tb_missed="Retry missed", tb_reset="Reset",
        views="Theory|Framework|Summary|Practice", remember="Remember.", hide_toc="Hide contents",
        fw_h="Framework: every way to analyse a case, on one map", fw_toc="Framework", fw_all="Whole map",
        fw_sub="The consulting-interview trees and every CODE course tool merged into one mind map (%d nodes), with the industries and the case types as two more branches. Open a branch from the contents or click its number knob; nodes with a picture open their theory diagram.",
        fw_q="Search the map: VRIO, OEE, airlines…", fw_of="of", fw_none="no match", fw_open="Open the theory step",
        fw_btns="Zoom out|Zoom in|Fit|Expand all|Collapse|Full screen",
        fw_help="Scroll or pinch to zoom · drag to move · click a knob to open a branch · / to search", desc="Study page for the CODE exam (business strategy): diagram-first theory, summary and cases with model answers.",
    ),
    "es": dict(
        title="Estrategia de empresa", doc_title="CODE: estrategia de empresa", unit="Unidad", intro="Introducción", keywords="Palabras clave",
        glance="Unidad %d de un vistazo: un dibujo por capítulo", exs="Ejemplos resueltos", exs_title="Ejemplos resueltos: unidad %d",
        exs_lead="Mini casos con números, como en el examen: piensa la respuesta y luego ábrela.", trap="Trampa de examen",
        sm_h="Resumen", sm_sub="La versión corta para el examen: una tarjeta por paso de teoría, con su dibujo, lo que hay que decir en el caso y la regla que recordar. Pulsa ↗ para abrir el paso completo.",
        open_step="Abrir el paso completo", toc="Índice", show_steps="Mostrar todos los pasos", cases="Casos", choose="Elegir un caso", progress="Tu progreso",
        course="Material del curso", new="Caso nuevo", st="Enunciado y anexos", t_single="una opción", t_multi="varias opciones", t_open="abierta",
        q="P", all_cases="Todos los casos", all_course="Todo el material del curso", all_new="Todos los casos nuevos", pre_course="Curso: ", pre_new="Nuevo: ",
        p_h="Casos de examen: preguntas y respuestas modelo",
        p_lede=("El examen final de CODE es un <b>caso práctico</b> con preguntas de razonamiento sobre la asignatura y alguna pregunta teórica. "
                "Aquí tienes %d casos (%d del material del curso y %d nuevos escritos en el mismo estilo), %d preguntas en total. "
                "Cada pregunta abierta tiene una <b>respuesta modelo</b>: estructura, análisis con números y recomendación. "
                "<b>Estudio</b> corrige pregunta a pregunta; <b>Examen</b> pone el tiempo que elijas y corrige al final. Cada intento se guarda en este navegador."),
        rules=("Corrección: <b>preguntas abiertas</b>, escribe tu respuesta, abre la respuesta modelo y puntúate (completa, a medias o fallada) como lo haría el profesor: "
               "estructura clara, herramienta bien aplicada, números del caso y una recomendación concreta. <b>Tipo test</b>: acierto = puntos completos, fallo = 0."),
        tb_mode="Estudio|Examen", tb_none="Sin tiempo", tb_score="Nota", tb_ans="respondidas", tb_of="de", tb_home="← Todos los casos", tb_grade="Corregir todo", tb_missed="Repetir falladas", tb_reset="Reiniciar",
        views="Teoría|Marco|Resumen|Práctica", remember="Recuerda.", hide_toc="Ocultar índice",
        fw_h="Marco: todas las formas de analizar un caso, en un mapa", fw_toc="Marco", fw_all="Mapa completo",
        fw_sub="Los árboles de consultoría y todas las herramientas de CODE en un solo mapa mental (%d nodos), con las industrias y los tipos de caso como dos ramas más. Abre una rama desde el índice o con su botón numérico; los nodos con dibujo abren su diagrama de teoría.",
        fw_q="Busca en el mapa: VRIO, OEE, aerolíneas…", fw_of="de", fw_none="sin resultados", fw_open="Abrir el paso de teoría",
        fw_btns="Alejar|Acercar|Encajar|Abrir todo|Plegar|Pantalla completa",
        fw_help="Rueda o pellizco para zoom · arrastra para moverte · pulsa un botón para abrir una rama · / para buscar", desc="Estudio para el examen de CODE (estrategia de empresa): teoría con diagramas, resumen y casos con respuesta modelo.",
    ),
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
        out.append("<h4>%s</h4><dl>%s</dl>" % (T("keywords"), "".join("<dt>%s</dt><dd>%s</dd>" % kv for kv in u.KEYWORDS)))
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
            out.append(step_html(st, "%d.%d.%d" % (n, ci, si)))
    exs = getattr(u, "EXS", None)
    if exs:
        ci = len(u.CHAPTERS) + 1
        out.append('<div class="chapter-h" id="ch-%d-%d"><span class="cn">%d.%d</span><h3 class="ch-t">%s</h3><p>%s</p></div>' % (
            n, ci, n, ci, T("exs"), getattr(u, "EXS_LEAD", T("exs_lead"))))
        out.append('<div class="step" id="u%d-ex"><h3><span class="n">%d.%d.1</span>%s</h3><div class="exs">' % (
            n, n, ci, getattr(u, "EXS_TITLE", T("exs_title") % n)))
        for k, (q, a) in enumerate(exs, 1):
            out.append('<details class="ex"><summary><b>%d.</b> %s</summary><div class="ex-a">%s</div></details>' % (k, q, a))
        out.append("</div></div>")
    out.append("</section>")
    return "\n".join(out)


def step_html(st, num):
    o = ['<div class="step" id="%s"><h3><span class="n">%s</span>%s</h3>' % (st["id"], num, st["title"])]
    o.append('<div class="kp">%s</div>' % paras(st["kp"]))
    if st.get("rule"):
        o.append('<p class="rule"><b>%s</b> %s</p>' % (T("remember"), st["rule"]))
    if st.get("fig"):
        o.append('<figure class="fig-box">%s<figcaption>%s</figcaption></figure>' % (st["fig"], st.get("cap", "")))
    if st.get("how"):
        o.append('<div class="how">%s</div>' % paras(st["how"]))
    if st.get("fig2"):
        o.append('<figure class="fig-box">%s<figcaption>%s</figcaption></figure>' % (st["fig2"], st.get("cap2", "")))
    if st.get("trap"):
        o.append('<details class="trap-more"><summary>%s</summary><p class="trap">%s</p></details>' % (T("trap"), st["trap"]))
    if st.get("more"):
        o.append('<div class="more">%s</div>' % st["more"])
    if st.get("exs"):
        o.append('<div class="exs">')
        for k, (q, a) in enumerate(st["exs"], 1):
            o.append('<details class="ex"><summary><b>%d.</b> %s</summary><div class="ex-a">%s</div></details>' % (k, q, a))
        o.append("</div>")
    o.append("</div>")
    return "".join(o)


def toc_html(units, cases_toc, fw_toc=""):
    o = ['<nav class="toc" id="toc-nav" aria-label="%s"><div class="toc-tools"><button type="button" id="toc-all">%s</button></div>' % (T("toc"), T("show_steps"))]
    o.append('<div class="cheat-toc csm"><h2>%s</h2><ol>%s</ol></div>' % (T("sm_h"), "".join(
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
def summary_html(units):
    o = ['<section class="cheat" id="cheat-summary"><h1>%s</h1><p class="sub">%s</p>' % (T("sm_h"), T("sm_sub"))]
    for u in units:
        n = u.N
        o.append('<div class="sm-unit" id="sm-u%d"><h2>%s %d: %s</h2><div class="sm-grid">' % (n, T("unit"), n, u.TITLE))
        big = getattr(u, "SM_BIG", None)
        if big:
            o.append('<div class="sm-card big"><h4>%s</h4>%s<ul>%s</ul>%s</div>' % (
                big["title"], ('<figure class="fig-box">%s<figcaption>%s</figcaption></figure>' % (svg_copy(big["fig"]), big.get("cap", ""))) if big.get("fig") else "",
                "".join("<li>%s</li>" % b for b in big.get("sm", [])),
                '<p class="sm-rule">%s</p>' % big["rule"] if big.get("rule") else ""))
        for ci, ch in enumerate(u.CHAPTERS, 1):
            for si, st in enumerate(ch["steps"], 1):
                fig = st.get("sm_fig") or st.get("fig")
                o.append('<div class="sm-card"><h4><span class="n">%d.%d.%d</span>%s<a href="#%s" title="%s">↗</a></h4>' % (
                    n, ci, si, st.get("sm_title", strip_tags(st["title"])), st["id"], T("open_step")))
                if fig:
                    o.append('<figure class="fig-box">%s<figcaption>%s</figcaption></figure>' % (svg_copy(fig), st.get("sm_cap", st.get("cap", ""))))
                o.append("<ul>%s</ul>" % "".join("<li>%s</li>" % b for b in st.get("sm", [])))
                if st.get("rule"):
                    o.append('<p class="sm-rule">%s</p>' % st["rule"])
                o.append("</div>")
        o.append("</div></div>")
    o.append("</section>")
    return "\n".join(o)


# ---------------------------------------------------------------- practice
def case_head(c):
    cur = c["kind"] == "course"
    badge = '<span class="case-badge %s">%s</span>' % ("curso" if cur else "nuevo", T("course") if cur else T("new"))
    tops = " ".join(str(t) for t in c["top"])
    meta = c.get("meta", "")
    o = ['<div class="test-head" id="%s" data-top="%s"><h2>%s</h2><p>%s%s</p>' % (c["id"], tops, c["title"], badge, (" " + meta) if meta else "")]
    if c.get("source"):
        o.append('<p class="case-src">%s</p>' % c["source"])
    if c.get("context") or c.get("exhibits"):
        o.append('<details class="case-st"%s><summary>%s</summary><div class="case-body">%s' % (
            "" if c.get("closed") else " open", T("st"), paras(c.get("context"))))
        for ex in c.get("exhibits", []):
            o.append('<div class="case-ex"><h4>%s</h4>%s</div>' % (ex["title"], ex["html"]))
        o.append("</div></details>")
    o.append("</div>")
    return "".join(o)


def question_html(q, k):
    pts = q["pts"]
    kind = "single" if q.get("opts") and not q.get("multiple") else ("multiple" if q.get("opts") else "open")
    tlabel = {"single": T("t_single"), "multiple": T("t_multi"), "open": T("t_open")}[kind]
    o = ['<article class="q" data-pts="%.2f" data-type="%s"><div class="q-top"><span class="q-num">%s%d</span><span class="q-topic">%s</span><span class="type">%s</span></div>' % (
        pts, kind, T("q"), k, q["topic"], tlabel)]
    stem = q["stem"].strip()
    if stem.startswith(("<p", "<div", "<ul", "<ol")):
        o.append('<div class="stem">%s</div>' % stem)
    else:
        o.append('<p class="stem">%s</p>' % stem)
    if q.get("opts"):
        o.append('<ol class="opts">%s</ol>' % "".join(
            '<li class="%s"><span class="L">%s</span><span>%s</span></li>' % ("ok" if ok else "no", "abcdefgh"[i], t)
            for i, (t, ok) in enumerate(q["opts"])))
        o.append('<div class="why ans">%s</div>' % paras(q.get("why", "")))
    else:
        o.append('<div class="why ans model">%s</div>' % paras(q["answer"]))
    o.append("</article>")
    return "".join(o)


def practice_html(cases, topn):
    n_q = sum(len(c["questions"]) for c in cases)
    n_course = sum(1 for c in cases if c["kind"] == "course")
    n_new = len(cases) - n_course
    opts = ['<option value="all">%s</option><option value="real">%s</option><option value="new">%s</option>' % (T("all_cases"), T("all_course"), T("all_new"))]
    for c in cases:
        opts.append('<option value="%s">%s%s</option>' % (c["id"], T("pre_course") if c["kind"] == "course" else T("pre_new"), esc(strip_tags(c["title"]))))
    m1, m2 = T("tb_mode").split("|")
    o = ['<section class="cheat practice" id="cheat-quiz" data-topn="%s">' % esc(json.dumps(topn, ensure_ascii=False))]
    o.append("<h1>%s</h1>" % T("p_h"))
    o.append('<p class="lede">%s</p>' % (T("p_lede") % (len(cases), n_course, n_new, n_q)))
    o.append('<div class="toolbar" role="group" aria-label="Test controls"><div class="seg" id="qz-mode"><button type="button" data-m="study" aria-pressed="true">%s</button>'
             '<button type="button" data-m="exam" aria-pressed="false">%s</button></div><select id="qz-time" aria-label="Timer">'
             '<option value="30">30 min</option><option value="45">45 min</option><option value="60">60 min</option><option value="90">90 min</option>'
             '<option value="120">120 min</option><option value="0">%s</option></select><select id="qz-test" aria-label="Case">%s</select>'
             '<span class="qstat">%s <b id="qz-score">0%%</b><span id="qz-max" hidden></span>, %s <b id="qz-ans">0</b> %s <b id="qz-n">0</b></span>'
             '<span class="qtimer" id="qz-timer" hidden>90:00</span><span class="tb-right"><button type="button" class="qbtn ghost" id="qz-home-btn">%s</button>'
             '<button type="button" class="qbtn" id="qz-grade">%s</button><button type="button" class="qbtn ghost" id="qz-missed">%s</button>'
             '<button type="button" class="qbtn ghost" id="qz-reset">%s</button></span></div><div id="qz-home"></div><div class="qgrid" id="qz-grid" aria-label="Questions"></div>' % (
                 m1, m2, T("tb_none"), "".join(opts), T("tb_score"), T("tb_ans"), T("tb_of"), T("tb_home"), T("tb_grade"), T("tb_missed"), T("tb_reset")))
    o.append('<p class="qrules">%s</p>' % T("rules"))
    for c in cases:
        o.append(case_head(c))
        for k, q in enumerate(c["questions"], 1):
            o.append(question_html(q, k))
    o.append("</section>")
    return "\n".join(o)


def cases_toc(cases):
    return "".join('<li><a href="#%s" class="qz-case-link" data-case="%s">%s</a></li>' % (
        c["id"], c["id"], esc(c.get("toc", strip_tags(c["title"])))) for c in cases)


# ---------------------------------------------------------------- page
def welcome(title):
    o, k = [], 0
    for w in title.split(" "):
        cs = []
        for ch in w:
            k += 1
            cs.append('<span class="wl-m"><span class="wl-c" style="animation-delay:%.3fs">%s</span></span>' % (0.02 + 0.022 * (k - 1), esc(ch)))
        o.append('<span class="wl-word">%s</span>' % "".join(cs))
    return '<div id="welcome" aria-hidden="true"><h1 aria-label="%s">%s</h1></div>' % (esc(title), " ".join(o))


def page(units, cases, home_html="", lang_link="", fw=None):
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
    body = ['<body>', welcome(T("title")),
            '<div id="view-switch" role="group" aria-label="View"><button type="button" data-view="key" data-f="theory" aria-pressed="true">%s</button>'
            '<button type="button" data-view="frame" aria-pressed="false">%s</button>'
            '<button type="button" data-view="summary" aria-pressed="false">%s</button><button type="button" data-view="quiz" aria-pressed="false">%s</button>%s</div>' % (v1, v4, v2, v3, lang_link),
            '<button id="toc-toggle" type="button" aria-controls="toc-nav" aria-expanded="true" aria-label="%s" title="%s (C)">'
            '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<rect x="3.5" y="4.5" width="17" height="15" rx="3"/><line x1="9" y1="4.5" x2="9" y2="19.5"/></svg></button>' % (T("hide_toc"), T("hide_toc")),
            '<div class="wrap">', toc_html(units, cases_toc(cases), fwmap.toc(fw, T) if fw else ""), "<main>",
            practice_html(cases, topn) if cases else "", fwmap.section(fw, T) if fw else "", summary_html(units),
            '<h1 id="dl-title">%s</h1>' % T("title"), home_html]
    for u in units:
        body.append(unit_html(u))
    body += ["</main></div>", "<script>%s</script>" % js, "<script>%s</script>" % js_extra, ("<script>%s</script>" % js_map) if fw else "", "</body></html>"]
    return head + "\n".join(body)


def _dir(kind):
    return kind if LANG == "en" else "%s_%s" % (kind, LANG)


def load_units(only=None):
    us = []
    for f in sorted(glob.glob(os.path.join(HERE, _dir("content"), "u[0-9][0-9].py"))):
        if only and os.path.basename(f)[:-3] not in only:
            continue
        us.append(load(f))
    us.sort(key=lambda u: u.N)
    return us


def load_cases(only=None):
    cs = []
    for f in sorted(glob.glob(os.path.join(HERE, _dir("cases"), "*.py"))):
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
    globals()["fwmap"] = fwmap
    fw = fwmap.parse(LANG)
    ids = {st["id"] for u in units for ch in u.CHAPTERS for st in ch["steps"]}
    lk = fwmap.links(fw)
    miss = sorted({g for g in lk if g not in ids})
    print("framework: %d nodes, %d diagram links, %d to steps not in this build%s" % (
        fwmap.count(fw), len(lk), len(miss), (": " + " ".join(miss)) if miss and not only else ""))
    h = page(units, cases, home, fw=fw)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(h)
    print("wrote %s: %d KB, %d units, %d cases, %d questions" % (
        out, len(h.encode()) // 1024, len(units), len(cases), sum(len(c["questions"]) for c in cases)))


if __name__ == "__main__":
    main()
