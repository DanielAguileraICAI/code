"""The Framework view: one zoomable mind map of every way to analyse a case.

Sources are indented outlines in build/framework/ (two spaces per level):
  mega.txt        the consulting-interview trees merged with every CODE course tool (root + branches)
  industries.txt  the Industries sheet, as one more branch
  cases.txt       the case-type templates, as one more branch
A line is "Label | note @step-id [L]": the note is a smaller second line, @step-id shows that theory step's main figure
(@step-id-f2, -f3... its extra slides; several @ on one line stack several pictures)
(as a picture after the node's children) and links to it, [L] puts a first-level branch on the left. # starts a comment.
unit_tree() builds the second map, "by unit", straight from the course content.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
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
            node = {}
            while True:
                m = re.search(r"\s+\[(L|R)\]$", t)
                if m:
                    node["s"] = m.group(1); t = t[:m.start()]; continue
                m = re.search(r"\s+@([a-z0-9-]+)$", t)
                if m:
                    node.setdefault("gs", []).insert(0, m.group(1)); t = t[:m.start()]; continue
                break
            if " | " in t:
                t, note = t.split(" | ", 1)
                node["n"] = note.strip()
            node["t"] = t.strip()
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
    s = re.sub(r"<[^>]+>", "", s or "")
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


def unit_tree(units, T):
    """The second map: the course unit by unit. Unit > chapter (note = its one-line glance, picture = its step) > the step's summary points."""
    root = {"t": T("fw_unit_root"), "n": T("fw_unit_note"), "k": []}
    half = (len(units) + 1) // 2
    for i, u in enumerate(units):
        un = {"t": "%s %d: %s" % (T("unit"), u.N, _plain(u.SHORT)), "n": _plain(u.TITLE), "a": "unit-%d" % u.N, "k": []}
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


def section(tree, utree, T):
    b = T("fw_btns").split("|")
    m = T("fw_maps").split("|")
    return (
        '<section class="cheat" id="cheat-frame" data-open="%s" data-of="%s" data-none="%s" data-go="%s">'
        '<h1 class="fw-sr">%s</h1>'
        '<div id="fw-bar"><span class="fw-maps" role="group" aria-label="%s"><button type="button" data-map="case" aria-pressed="true">%s</button>'
        '<button type="button" data-map="unit" aria-pressed="false">%s</button></span>'
        '<input type="search" id="fw-q" placeholder="%s" aria-label="%s" autocomplete="off"><span id="fw-n"></span>'
        '<span class="fw-zoom"><button type="button" data-fw="out" title="%s" aria-label="%s">−</button><button type="button" data-fw="in" title="%s" aria-label="%s">+</button>'
        '<button type="button" data-fw="fit">%s</button><button type="button" data-fw="all">%s</button><button type="button" data-fw="reset">%s</button></span></div>'
        '<div id="fw-stage"><svg id="fw-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s"><g id="fw-vp"></g></svg>'
        '<a id="fw-go" href="#" hidden>%s</a>'
        '<div id="fw-panel" aria-live="polite"></div><div id="fw-help">%s</div></div>'
        '<script type="application/json" id="fw-data">%s</script><script type="application/json" id="fw-data-unit">%s</script></section>'
        % (T("fw_open"), T("fw_of"), T("fw_none"), T("fw_go"), T("fw_h"), T("fw_maps_l"), m[0], m[1], T("fw_q"), T("fw_q"),
           b[0], b[0], b[1], b[1], b[2], b[3], b[4], T("fw_h"), T("fw_go"), T("fw_help"), _json(tree), _json(utree)))


def preview(T):
    """The clickable picture of the map at the start of the Theory view."""
    sub = '<span>%s</span>' % T("fw_prev_sub") if T("fw_prev_sub") else ""
    return ('<a class="fw-prev" id="fw-prev" href="#cheat-frame"><span class="fw-prev-t"><b>%s</b>%s</span>'
            '<svg id="fw-prev-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s"></svg><span class="fw-prev-b">%s</span></a>'
            % (T("fw_prev_h"), sub, T("fw_h"), T("fw_prev_btn")))
