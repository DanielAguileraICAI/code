"""Choice questions generated from the course study sheet (build/sheet.py), for the practice bank and the final simulation.

The sheet asks the student to learn three things per tool: its one-line definition, the question it answers and the phase
of the strategy process where it fits. Each becomes a single-choice question:

  A. "Which tool answers 'Where do we put resources first?'"  distractors: other tools of the same module, then phase
  B. "Which definition matches the BCG matrix?"                distractors: definitions from the same module, then phase
  C. "Which phase does the BCG matrix belong to?"              options: the four phases
  plus A and B for the four digital business models (module 6).

Generation is deterministic (seeded by the question key), so every build gives the same questions and option order.
    python3 build/sheetquiz.py      -> prints a count and one sample question
"""
import hashlib
import random
import re

import sheet

TXT = {
    "en": dict(
        title="Study sheet: tools, definitions and phases",
        meta=("%d questions generated from the course study sheet: which tool answers a question, which definition fits a tool, "
              "and where each tool sits in the strategy process."),
        a='Which tool answers this question: <b>“%s”</b>',
        b="Which definition matches <b>%s</b>?",
        c="In the strategy process, which phase does <b>%s</b> belong to?",
        da='Which digital business model (MIT CISR) answers this question: <b>“%s”</b>',
        db="Which description fits the <b>%s</b> digital business model?",
        ta="Tool for a question", tb="Definition", tc="Phase", tda="Digital model for a question", tdb="Digital model by its description",
        why='<p><b>%s</b>: %s. It answers <i>“%s”</i></p><p class="ss-where">Phase %d, %s. %s, %s (course case: %s).</p>',
        dwhy='<p><b>%s</b> (%s): %s. Wins by: %s. Main risk: %s. It answers <i>“%s”</i> Examples: %s.</p>',
        phase="%d. %s: <i>%s</i>", src="Study sheet, %s: %s",
        card=dict(type="Question bank", brief="Choice questions built from the study sheet: which tool answers a question, what it means and its phase."),
    ),
    "es": dict(
        title="Ficha de estudio: herramientas, definiciones y fases",
        meta=("%d preguntas generadas a partir de la ficha de estudio del curso: qué herramienta responde a cada pregunta, "
              "qué definición corresponde a cada herramienta y en qué fase del proceso estratégico encaja."),
        a="Herramienta que responde a esta pregunta: <b>«%s»</b>",
        b="¿Qué definición corresponde a <b>%s</b>?",
        c="En el proceso estratégico, ¿en qué fase encaja <b>%s</b>?",
        da="Modelo de negocio digital (MIT CISR) que responde a esta pregunta: <b>«%s»</b>",
        db="¿Qué descripción corresponde al modelo de negocio digital <b>%s</b>?",
        ta="Herramienta para una pregunta", tb="Definición", tc="Fase", tda="Modelo digital para una pregunta", tdb="Modelo digital por su descripción",
        why='<p><b>%s</b>: %s. Responde a <i>«%s»</i></p><p class="ss-where">Fase %d, %s. %s, %s (caso del curso: %s).</p>',
        dwhy='<p><b>%s</b> (%s): %s. Gana con: %s. Riesgo principal: %s. Responde a <i>«%s»</i> Ejemplos: %s.</p>',
        phase="%d. %s: <i>%s</i>", src="Ficha de estudio, %s: %s",
        card=dict(type="Banco de preguntas", brief="Preguntas tipo test sacadas de la ficha: qué herramienta responde a cada pregunta, qué significa y en qué fase va."),
    ),
}


def _rng(key):
    return random.Random(int(hashlib.md5(key.encode("utf-8")).hexdigest()[:12], 16))


def _slug(s):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", s).lower()).strip("-")


def _low(d):
    """A definition as an option or inside a sentence: first letter lower-case unless it starts an acronym or a name."""
    return d if re.match(r"^[A-Z]{2}|^[A-Z][a-z]+ [A-Z]", d) else d[:1].lower() + d[1:]


def _en_slugs():
    """Question keys come from the English names (sheet.PHASES / sheet.DBM as written, before sheet.use switches language),
    so both editions share keys and the history of a question follows it from one language to the other."""
    global _EN
    if _EN is None:   # a fresh copy of sheet.py: its globals are still the English ones whatever sheet.use() did
        import importlib.util
        spec = importlib.util.spec_from_file_location("_sheet_en", sheet.__file__)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        _EN = ([_slug(t[0]) for p in m.PHASES for md in p[4] if isinstance(md[4], list) for t in md[4]], [_slug(d[0]) for d in m.DBM])
    return _EN


_EN = None


def tools():
    out, en = [], _en_slugs()[0]
    for pn, pt, pq, _line, mods in sheet.PHASES:
        for label, mtitle, case, _ml, ts in mods:
            if not isinstance(ts, list):
                continue
            for name, es, d, q, sid in ts:
                k = len(out)
                out.append(dict(name=name, es=es, d=d, q=q, sid=sid, pn=pn, pt=pt, pq=pq, mod=label, mt=mtitle, case=case,
                                slug=en[k] if k < len(en) else _slug(name)))
    return out


def _pick(rng, pool, n):
    pool = list(pool)
    rng.shuffle(pool)
    return pool[:n]


def _distractors(rng, t, ts, attr, n=3):
    """n other tools: same module first, then same phase, then any; never one with the same value of attr."""
    seen = {t[attr]}
    out = []
    for group in ([x for x in ts if x["mod"] == t["mod"]], [x for x in ts if x["pn"] == t["pn"] and x["mod"] != t["mod"]],
                  [x for x in ts if x["pn"] != t["pn"]]):
        for x in _pick(rng, group, len(group)):
            if len(out) == n:
                return out
            if x is t or x[attr] in seen:
                continue
            seen.add(x[attr])
            out.append(x)
    return out


def _shuffled(rng, right, wrong):
    opts = [(right, True)] + [(w, False) for w in wrong]
    rng.shuffle(opts)
    return opts


def _label(t):
    return "%s (%s)" % (t["name"], t["es"]) if t["es"] else t["name"]


def questions(lang="en"):
    X = TXT[lang]
    ts = tools()
    qs = []

    def why(t):
        return X["why"] % (_label(t), _low(t["d"]), t["q"], t["pn"], t["pt"], t["mod"], t["mt"], t["case"])

    for t in ts:
        src = X["src"] % (t["mod"], t["mt"])
        k = "qz-sheet|a-" + t["slug"]
        r = _rng(k)
        qs.append(dict(key=k, tool=t["slug"], phase=t["pn"], step=t["sid"], src=src, pts=1, topic="%s: %s" % (X["ta"], t["name"]),
                       stem=X["a"] % t["q"], opts=_shuffled(r, _label(t), [_label(x) for x in _distractors(r, t, ts, "q")]), why=why(t)))
        k = "qz-sheet|b-" + t["slug"]
        r = _rng(k)
        qs.append(dict(key=k, tool=t["slug"], phase=t["pn"], step=t["sid"], src=src, pts=1, topic="%s: %s" % (X["tb"], t["name"]),
                       stem=X["b"] % _label(t), opts=_shuffled(r, t["d"], [x["d"] for x in _distractors(r, t, ts, "d")]), why=why(t)))
        k = "qz-sheet|c-" + t["slug"]
        qs.append(dict(key=k, tool=t["slug"], phase=t["pn"], step=t["sid"], src=src, pts=1, topic="%s: %s" % (X["tc"], t["name"]),
                       stem=X["c"] % _label(t), opts=[(X["phase"] % (p[0], p[1], p[2]), p[0] == t["pn"]) for p in sheet.PHASES], why=why(t)))
    # module 6: the four digital business models (DBM)
    d6 = [m for p in sheet.PHASES for m in p[4] if m[4] == "dbm"]
    if d6:
        label, mtitle = d6[0][0], d6[0][1]
        pn = [p[0] for p in sheet.PHASES if any(m[4] == "dbm" for m in p[4])][0]
        src = X["src"] % (label, mtitle)
        den = _en_slugs()[1]
        for di, (name, es, what, wins, risk, qq, ex) in enumerate(sheet.DBM):
            slug = den[di] if di < len(den) else _slug(name)
            w = X["dwhy"] % (name, es, _low(what), _low(wins), _low(risk), qq, ex)
            k = "qz-sheet|da-" + slug
            qs.append(dict(key=k, tool="dbm-" + slug, phase=pn, step="u8-dbm", src=src, pts=1, topic="%s: %s" % (X["tda"], name),
                           stem=X["da"] % qq, opts=[("%s (%s)" % (m[0], m[1]), m[0] == name) for m in sheet.DBM], why=w))
            k = "qz-sheet|db-" + slug
            r = _rng(k)
            qs.append(dict(key=k, tool="dbm-" + slug, phase=pn, step="u8-dbm", src=src, pts=1, topic="%s: %s" % (X["tdb"], name),
                           stem=X["db"] % name.lower() if lang == "en" else X["db"] % name,
                           opts=_shuffled(r, what, [m[2] for m in sheet.DBM if m[0] != name]), why=w))
    for q in qs:
        texts = [o for o, _ in q["opts"]]
        if sum(1 for _, ok in q["opts"] if ok) != 1 or len(set(texts)) != len(texts) or len(texts) < 4:
            raise SystemExit("sheetquiz: bad options for %s" % q["key"])
        if "\u00b7" in repr(q):
            raise SystemExit("sheetquiz: middle dot in %s" % q["key"])
    return qs


def case(lang="en", steps=None):
    """The generated questions as one practice block shaped like a case (kind 'sheet'); steps = known step ids."""
    qs = questions(lang)
    if steps is not None:
        qs = [q for q in qs if q["step"] in steps]
    units = sorted({int(re.match(r"u(\d+)-", q["step"]).group(1)) for q in qs})
    return dict(id="qz-sheet", kind="sheet", order=99, title=TXT[lang]["title"], toc=TXT[lang]["title"], top=units,
                meta=TXT[lang]["meta"] % len(qs), card=TXT[lang]["card"], questions=qs)


if __name__ == "__main__":
    qs = questions()
    print(len(qs), "questions from", len(tools()), "tools and", len(sheet.DBM), "digital models")
    q = qs[0]
    print(re.sub(r"<[^>]+>", "", q["stem"]))
    for o, ok in q["opts"]:
        print("  %s %s" % ("*" if ok else " ", re.sub(r"<[^>]+>", "", o)))
