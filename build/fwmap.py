"""The Framework view: one zoomable mind map of every way to analyse a case.

Sources are indented outlines in build/framework/ (two spaces per level):
  mega.txt        the case-analysis trees merged with every CODE course tool (root + branches)
  industries.txt  the Industries sheet, as one more branch
  cases.txt       the case-type templates, as one more branch
A line "~ Label | note" is a loose note of the node above it: no branch line, shown beside that node's slides.
A framework node may end in %grid, %flow, %cycle, %stack, %matrix, %diamond or %star: its points (children) are then
drawn as a one-glance summary in that shape (glance.py), first on the map and at the top of its theory step.
A line is "Label | note @step-id [L]": the note is a smaller second line, @step-id shows that theory step's main figure
(@step-id-f2, -f3... its extra slides; several @ on one line stack several pictures)
(as a picture after the node's children) and links to it, [L] puts a first-level branch on the left. # starts a comment.
unit_tree() builds the second map, "by unit", straight from the course content.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))

# section numbers such as "(3.3.1)" or "(cinco fuerzas, 3.3.1)" add nothing for the reader: drop them from notes, captions and the map
_R = r"\d{1,2}\.\d{1,2}\.\d{1,2}(?:\s*(?:a|to|y|and|,)\s*\d{1,2}\.\d{1,2}\.\d{1,2})*"
def _paren(m):
    """A bracket made only of section numbers (and words like see, template, step) goes; one with real content stays."""
    inner = m.group(1)
    if re.search(r"\d{1,2}\.\d{1,2}\.\d{1,2}", inner):
        rest = re.sub(r"\d{1,2}\.\d{1,2}\.\d{1,2}", "", inner)
        rest = re.sub(r"\b(?:ver|véase|see|cf|plantilla|plantillas|template|templates|paso|step|y|and|a|to|unidad|unit|en|in)\b", "", rest, flags=re.I)
        if not re.sub(r"[\s,;.:]", "", rest):
            return ""
    return m.group(0)


def strip_refs(s):
    if not s:
        return s
    s = re.sub(r"\s*\(([^()]*)\)", _paren, s)
    s = re.sub(r"\(" + _R + r"\s*[,;]\s*", "(", s)   # "(4.2.1; cost drivers)" -> "(cost drivers)"
    s = re.sub(r"\b(El paso|el paso|Paso|paso|The step|the step|Step|step)\s+(\d{1,2})\.\d{1,2}\.\d{1,2}\b",
               lambda m: {"El paso": "La unidad ", "el paso": "la unidad ", "Paso": "La unidad ", "paso": "la unidad ",
                          "The step": "Unit ", "the step": "unit ", "Step": "Unit ", "step": "unit "}[m.group(1)] + m.group(2), s)
    s = re.sub(r"\b(el|la|the one) (de|of) (\d{1,2})\.\d{1,2}\.\d{1,2}\b",
               lambda m: m.group(1) + " " + m.group(2) + (" la unidad " if m.group(2) == "de" else " unit ") + m.group(3), s)
    s = re.sub(r"[,;]\s*" + _R + r"\)", ")", s)
    s = re.sub(r",\s*" + _R + r"(?=\s*;)", "", s)   # "(BCG, 4.5.1; diversification, 7.3.1)" -> "(BCG; diversification)"
    s = re.sub(r"\s*\(" + _R + r"\)", "", s)
    s = re.sub(r"\s*\((?:unit|unidad|units|unidades) \d{1,2}(?:\s*(?:a|to|y|and|,)\s*\d{1,2})*\)", "", s)
    # inside a sentence: "the break-even of 5.2.1" -> "the break-even"; "are in 4.1.1" -> "are in unit 4"
    s = re.sub(r"\s+(?:de|of|from|del)\s+" + _R + r"(?=[\s.,;:)]|$)", "", s)
    s = re.sub(r"\b(en|in)\s+(\d{1,2})\.\d{1,2}\.\d{1,2}\b", lambda m: m.group(1) + (" la unidad " if m.group(1) == "en" else " unit ") + m.group(2), s)
    return s

FILES = ["mega.txt", "industries.txt", "cases.txt"]


def path(lang, fn):
    """framework_xx/<fn> when that translation exists, otherwise the English file."""
    p = os.path.join(HERE, "framework_" + lang, fn)
    return p if lang != "en" and os.path.exists(p) else os.path.join(HERE, "framework", fn)


def parse(lang="en"):
    root, stack, seen = None, [], {}
    for fn in FILES:
        for no, ln in enumerate(open(path(lang, fn), encoding="utf-8").read().split("\n"), 1):
            if not ln.strip() or ln.lstrip().startswith("#"):
                continue
            ind = len(ln) - len(ln.lstrip(" "))
            if ind % 2:
                raise SystemExit("%s:%d odd indentation" % (fn, no))
            lv, t = ind // 2, ln.strip()
            if t.startswith("~ "):
                # a loose note: belongs to the node above, drawn beside its slides with no branch line; it has no children
                if lv == 0 or lv > len(stack):
                    raise SystemExit("%s:%d a loose note needs a parent node" % (fn, no))
                t = t[2:].strip()
                if re.search(r"@[a-z0-9-]+", t):
                    raise SystemExit("%s:%d a loose note cannot carry a slide" % (fn, no))
                ln_ = {"t": strip_refs(t.split(" | ", 1)[0].strip())}
                if " | " in t:
                    ln_["n"] = strip_refs(t.split(" | ", 1)[1].strip())
                stack[lv - 1].setdefault("ln", []).append(ln_)
                stack[lv:] = []
                continue
            node = {}
            while True:
                m = re.search(r"\s+\[(L|R)\]$", t)
                if m:
                    node["s"] = m.group(1); t = t[:m.start()]; continue
                m = re.search(r"\s+%(grid|flow|cycle|stack|matrix|diamond|star)$", t)
                if m:
                    node["lay"] = m.group(1); t = t[:m.start()]; continue
                m = re.search(r"\s+@([a-z0-9-]+)$", t)
                if m:
                    node.setdefault("gs", []).insert(0, m.group(1)); t = t[:m.start()]; continue
                break
            if " | " in t:
                t, note = t.split(" | ", 1)
                node["n"] = strip_refs(note.strip())
            node["t"] = strip_refs(t.strip())
            if node.get("gs"):
                node["g"] = node["a"] = node["gs"][0]
                if len(node["gs"]) == 1:
                    del node["gs"]
            for g in node.get("gs", [node["g"]] if node.get("g") else []):
                seen.setdefault(re.sub(r"-f1$", "", g), []).append("%s:%d" % (fn, no))
            if lv == 0:
                if root is not None:
                    raise SystemExit("%s:%d second root" % (fn, no))
                root, stack = node, [node]
                continue
            if lv > len(stack):
                raise SystemExit("%s:%d jumps a level" % (fn, no))
            stack[lv - 1].setdefault("k", []).append(node)
            stack[lv:] = [node]
    root["dups"] = {g: w for g, w in seen.items() if len(w) > 1}
    return root


def _plain(s):
    s = strip_refs(re.sub(r"<[^>]+>", "", s or ""))
    return re.sub(r"\s+", " ", s.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&nbsp;", " ")).strip()


def _bullet(s):
    s = _plain(s)
    m = re.match(r"^([^:]{3,46}):\s+(.+)$", s)
    return {"t": m.group(1), "n": m.group(2)} if m else {"t": s}


def _nfig(st):
    return (1 if st.get("fig") else 0) + (1 if st.get("fig2") else 0) + len(st.get("figs", []))


def _slides(st):
    """Every slide of a step for the unit map, main figure first (ids as build.fig_html gives them)."""
    return ["%s-f%d" % (st["id"], k) for k in range(1, _nfig(st) + 1)]


def _names(title):
    """A unit's note on the map: the tools its title lists after the colon ("The environment: PESTEL, five forces and the
    Diamond" -> "PESTEL, five forces and the Diamond"); a title that is only a tagline ("Making it happen: ...") gives none."""
    t = _plain(title)
    if ": " not in t:
        return ""
    rest = t.split(": ", 1)[1]
    return rest[:1].upper() + rest[1:] if "," in rest else ""


def unit_tree(units, T):
    """The second map: the course unit by unit. Unit (note = the tools it covers) > chapter (note = its one-line glance,
    picture = its step) > the step's summary points. The root has no note."""
    root = {"t": T("fw_unit_root"), "k": []}
    half = (len(units) + 1) // 2
    for i, u in enumerate(units):
        un = {"t": "%s %d: %s" % (T("unit"), u.N, _plain(u.SHORT)), "a": "unit-%d" % u.N, "k": []}
        names = _names(u.TITLE)
        if names:
            un["n"] = names
        if i >= half:
            un["s"] = "L"
        for ci, ch in enumerate(u.CHAPTERS, 1):
            steps = ch.get("steps", [])
            cn = {"t": _plain(ch["title"]), "a": "ch-%d-%d" % (u.N, ci)}
            if ch.get("gl"):
                cn["n"] = _plain(ch["gl"])
            if len(steps) == 1:
                cn["g"] = cn["a"] = steps[0]["id"]
                if _nfig(steps[0]) > 1:
                    cn["gs"] = _slides(steps[0])
                cn["k"] = [_bullet(b) for b in steps[0].get("sm", [])]
            else:
                cn["k"] = []
                for st in steps:
                    sn = {"t": _plain(st["title"]), "g": st["id"], "a": st["id"], "k": [_bullet(b) for b in st.get("sm", [])]}
                    if _nfig(st) > 1:
                        sn["gs"] = _slides(st)
                    if st.get("rule"):
                        sn["n"] = _plain(st["rule"])
                    cn["k"].append(sn)
            if not cn["k"]:
                del cn["k"]
            un["k"].append(cn)
        root["k"].append(un)
    return root


def count(n):
    return 1 + sum(count(c) for c in n.get("k", []))


def links(n, out=None):
    out = [] if out is None else out
    out.extend(n.get("gs", [n["g"]] if n.get("g") else []))
    for c in n.get("k", []):
        links(c, out)
    return out


def _json(tree):
    return json.dumps({k: v for k, v in tree.items() if k != "dups"}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


# the map's view controls: icon buttons in the bottom-left corner, each named by its tooltip
_ICONS = {
    "out": '<path d="M5 12h14"/>',
    "in": '<path d="M12 5v14M5 12h14"/>',
    "fit": '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
    "all": '<path d="M12 3v7M8.5 6.5 12 3l3.5 3.5M12 21v-7M8.5 17.5 12 21l3.5-3.5M4 12h16"/>',
    "reset": '<path d="M12 3v6M8.5 5.5 12 9l3.5-3.5M12 21v-6M8.5 18.5 12 15l3.5 3.5M4 12h16"/>',
}


def _tools(b):
    keys = ["out", "in", "fit", "all", "reset"]
    return '<div class="fw-tools" role="toolbar">%s</div>' % "".join(
        '<button type="button" data-fw="%s" title="%s" aria-label="%s"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></button>%s'
        % (k, b[i], b[i], _ICONS[k], '<span class="fw-sep"></span>' if k == "in" else "") for i, k in enumerate(keys))


def section(tree, utree, T, ttree=None):
    b = T("fw_btns").split("|")
    m = T("fw_maps").split("|")
    return (
        '<section class="cheat" id="cheat-frame" data-open="%s" data-of="%s" data-none="%s" data-go="%s">'
        '<h1 class="fw-sr">%s</h1>'
        '<div id="fw-bar"><span class="fw-maps" role="group" aria-label="%s"><button type="button" data-map="case" aria-pressed="true">%s</button>'
        '<button type="button" data-map="unit" aria-pressed="false">%s</button><button type="button" data-map="tools" aria-pressed="false">%s</button></span>'
        '<input type="search" id="fw-q" placeholder="%s" aria-label="%s" autocomplete="off"><span id="fw-n"></span>'
        '</div>'
        '<div id="fw-stage"><svg id="fw-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s"><g id="fw-vp"></g></svg>'
        '<a id="fw-go" href="#" hidden>%s</a>'
        '<div id="fw-panel" aria-live="polite"></div>%s</div>'
        '<script type="application/json" id="fw-data">%s</script><script type="application/json" id="fw-data-unit">%s</script><script type="application/json" id="fw-data-tools">%s</script></section>'
        % (T("fw_open"), T("fw_of"), T("fw_none"), T("fw_go"), T("fw_h"), T("fw_maps_l"), m[0], m[1], m[2], T("fw_q"), T("fw_q"),
           T("fw_h"), T("fw_go"), _tools(b), _json(tree), _json(utree), _json(ttree or {"t": "", "k": []})))


def preview(T):
    """The clickable picture of the map at the start of the Theory view."""
    sub = '<span>%s</span>' % T("fw_prev_sub") if T("fw_prev_sub") else ""
    return ('<a class="fw-prev" id="fw-prev" href="#cheat-frame"><span class="fw-prev-t"><b>%s</b>%s</span>'
            '<svg id="fw-prev-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s"></svg><span class="fw-prev-b">%s</span></a>'
            % (T("fw_prev_h"), sub, T("fw_h"), T("fw_prev_btn")))
