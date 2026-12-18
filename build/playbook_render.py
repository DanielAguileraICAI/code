"""The exam playbook: one card per kind of exam question, in the answer-first shape Daniel uses in the exam.

Each card (playbook/pb_*.py, ENTRIES = [dict(...)]) has `id`, `group`, `step` (theory step id the card links to) and one dict per
language with:
    name   the tool or question type
    ask    2-3 ways the exam asks it (paraphrased stems)
    tool   the opening phrase: the tool's real name and one sentence that sums it up
    first  the answer line to write first, with [blanks] to fill from the case
    grid   dict(head=[...], rows=[[...], ...]) the analysis to fill in, or
    steps  a list of analysis points, when the analysis is not a grid
    close  the closing line, with [blanks]
    ex     the answer line filled in for a real course case (Veritas, Termoibérica...)
    trap   what costs points
[text in square brackets] is drawn as a blank to fill.
"""
import glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__))

GROUPS = [
    ("purpose", "Propósito, grupos de interés y estrategia", "Purpose, stakeholders and strategy"),
    ("env", "Entorno y sector", "Environment and industry"),
    ("inside", "Dentro de la empresa y números", "Inside the firm and the numbers"),
    ("comp", "Estrategia competitiva", "Competitive strategy"),
    ("corp", "Estrategia corporativa y crecimiento", "Corporate strategy and growth"),
    ("intl", "Estrategia internacional", "International strategy"),
    ("digital", "Digital, innovación y modelo de negocio", "Digital, innovation and business model"),
    ("sust", "Sostenibilidad, ESG y propósito", "Sustainability, ESG and purpose"),
    ("talent", "Talento", "Talent"),
    ("impl", "Implantación y control", "Implementation and control"),
    ("integ", "Pregunta integradora y teoría", "Integrating question and theory"),
]

UI = {
    "es": dict(h="Playbook de examen", ask="Cómo lo preguntan", s1="Responde", s2="Analiza", s3="Cierra", ex="Ejemplo", trap="Lo que resta",
               open="Abrir en la teoría", n="%d tipos de pregunta",
               lede="Una ficha por tipo de pregunta del examen. Cada respuesta sigue el mismo orden: <b>la herramienta y una frase que la resume</b>, "
                    "<b>la respuesta en la primera línea</b>, el análisis con datos del caso y una conclusión. Lo que va entre corchetes se rellena "
                    "con el caso.",
               rules=[("Primero la respuesta", "La primera línea contesta exactamente lo que pide el enunciado y nombra el modelo. Si el tiempo se acaba, el punto ya está."),
                      ("Una línea por elemento, no párrafos", "El examen es texto plano, sin tablas: cada factor, fuerza o cuadrante en una sola línea, con su evidencia y una cifra. Si hay dos momentos, los dos en la misma línea: Político: sin apoyo (0) → Pacto Verde, 25% de superficie ecológica en 2030 (+1)."),
                      ("Cifras del caso", "Dos o tres cifras por apartado, con la operación escrita (106 / 2.528 = 4,2%) y lo que significa."),
                      ("Cierra cada apartado", "Una frase en negrita que responde al verbo del enunciado: concluye, recomienda, identifica."),
                      ("Tiempo", "Con 8 preguntas en unas 3 horas: 20 minutos de lectura y unos 18 por pregunta. Un apartado del 35% son unos 6 minutos y 120 a 150 palabras.")]),
    "en": dict(h="Exam playbook", ask="How the exam asks it", s1="Answer", s2="Analyse", s3="Close", ex="Example", trap="What costs points",
               open="Open in the theory", n="%d question types",
               lede="One card per kind of exam question. Every answer follows the same order: <b>the tool and one sentence that sums it up</b>, "
                    "<b>the answer in the first line</b>, the analysis with the case's data, and a conclusion. Text in square brackets is filled "
                    "from the case.",
               rules=[("Answer first", "The first line answers exactly what the question asks and names the model. If time runs out, the point is already banked."),
                      ("One line per element, not paragraphs", "The exam is plain text with no tables: each factor, force or quadrant on a single line, with its evidence and a figure. With two moments, both on the same line: Political: no support (0) → Green Deal, 25% of farmland organic by 2030 (+1)."),
                      ("The case's figures", "Two or three figures per sub-part, with the operation written out (106 / 2,528 = 4.2%) and what it means."),
                      ("Close every sub-part", "One bold sentence that answers the question's verb: conclude, recommend, identify."),
                      ("Time", "With 8 questions in about 3 hours: 20 minutes of reading and about 18 per question. A 35% sub-part is about 6 minutes and 120 to 150 words.")]),
}


def load_entries(load):
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "playbook", "pb_*.py"))):
        out.extend(load(f).ENTRIES)
    order = {g[0]: i for i, g in enumerate(GROUPS)}
    for e in out:
        if e["group"] not in order:
            raise SystemExit("playbook %s: unknown group %s" % (e["id"], e["group"]))
    return sorted(out, key=lambda e: order[e["group"]])


def _blank(s):
    return re.sub(r"\[([^\]]+)\]", r'<span class="pb-b">\1</span>', s)


def html(lang, load, idx):
    """The playbook section. idx: theory steps by id (for the link); an unknown step is an error."""
    U = UI[lang]
    es = load_entries(load)
    if not es:
        return ""
    gi = 1 if lang == "es" else 2
    o = ['<h2 class="sm-cards-h" id="sm-play">%s</h2><div class="pb">' % U["h"]]
    o.append('<p class="pb-lede">%s</p><ol class="pb-rules">%s</ol>' % (U["lede"], "".join('<li><b>%s.</b> %s</li>' % r for r in U["rules"])))
    for g in GROUPS:
        cards = [e for e in es if e["group"] == g[0]]
        if not cards:
            continue
        o.append('<h3 class="pb-g">%s</h3><div class="pb-grid">' % g[gi])
        for e in cards:
            d = e[lang]
            if e.get("step") and e["step"] not in idx:
                raise SystemExit("playbook %s: unknown theory step %s" % (e["id"], e["step"]))
            link = ' <a href="#%s" class="pb-open" title="%s">↗</a>' % (e["step"], U["open"]) if e.get("step") else ""
            if d.get("grid"):
                gr = d["grid"]
                # the exam is typed in a plain-text box (no tables, Daniel): each row becomes the line he types
                line = lambda r, f: "<b>%s:</b> %s" % (f(r[0]), ", ".join(f(c) for c in r[1:]))
                ana = '<div class="pb-lines"><p class="pb-lh">%s</p>%s</div>' % (
                    line(gr["head"], lambda x: x), "".join("<p>%s</p>" % line(r, _blank) for r in gr["rows"]))
            else:
                ana = "<ul>%s</ul>" % "".join("<li>%s</li>" % _blank(s) for s in d.get("steps", []))
            o.append(
                '<details class="pb-card" id="pb-%s"><summary><b>%s</b>%s</summary><div class="pb-body">'
                '<p class="pb-ask"><span class="pb-k">%s</span>%s</p>'
                '<div class="pb-step"><span class="pb-n">1</span><div><span class="pb-k">%s</span><p class="pb-tool">%s</p><p class="pb-first">%s</p></div></div>'
                '<div class="pb-step"><span class="pb-n">2</span><div><span class="pb-k">%s</span>%s</div></div>'
                '<div class="pb-step"><span class="pb-n">3</span><div><span class="pb-k">%s</span><p class="pb-first">%s</p></div></div>'
                '%s<p class="pb-trap"><span class="pb-k">%s</span>%s</p></div></details>' % (
                    e["id"], d["name"], link, U["ask"], "".join("<span class=\"pb-q\">%s</span>" % _blank(a) for a in d["ask"]),
                    U["s1"], d["tool"], _blank(d["first"]), U["s2"], ana, U["s3"], _blank(d["close"]),
                    '<p class="pb-ex"><span class="pb-k">%s</span>%s</p>' % (U["ex"], d["ex"]) if d.get("ex") else "", U["trap"], d["trap"]))
        o.append("</div>")
    o.append("</div>")
    return "".join(o)


def count(load):
    return len(load_entries(load))


def validate(entries, step_ids):
    """Errors in the playbook cards: missing fields, unknown steps, house rules (no middle dot, no italics), unbalanced blanks."""
    errs, seen = [], set()
    need = ("name", "ask", "tool", "first", "close", "trap")
    for e in entries:
        w = "playbook %s" % e.get("id")
        if e.get("id") in seen: errs.append(w + ": duplicate id")
        seen.add(e.get("id"))
        if e.get("step") and e["step"] not in step_ids: errs.append(w + ": unknown step " + e["step"])
        for lang in ("en", "es"):
            d = e.get(lang)
            if not d: errs.append("%s: no %s" % (w, lang)); continue
            for k in need:
                if not d.get(k): errs.append("%s %s: missing %s" % (w, lang, k))
            if not (d.get("grid") or d.get("steps")): errs.append("%s %s: needs grid or steps" % (w, lang))
            if d.get("grid"):
                n = len(d["grid"]["head"])
                for r in d["grid"]["rows"]:
                    if len(r) != n: errs.append("%s %s: a grid row has %d cells, the head %d" % (w, lang, len(r), n))
            txt = repr(d)
            if "·" in txt: errs.append("%s %s: middle dot" % (w, lang))
            if re.search(r"<(i|em)[\s>]", txt): errs.append("%s %s: italics" % (w, lang))
            if txt.count("[") != txt.count("]"): errs.append("%s %s: unbalanced [blanks]" % (w, lang))
        if e.get("en") and e.get("es"):
            for k in ("ask",):
                if len(e["en"].get(k, [])) != len(e["es"].get(k, [])): errs.append(w + ": en and es differ in " + k)
    return errs
