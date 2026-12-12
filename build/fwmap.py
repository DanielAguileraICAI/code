"""The Framework view: one zoomable mind map of every way to analyse a case.

Sources are indented outlines in build/framework/ (two spaces per level):
  mega.txt        the consulting-interview trees merged with every CODE course tool (root + branches)
  industries.txt  the Industries sheet, as one more branch
  cases.txt       the case-type templates, as one more branch
A line may end with " @step-id" (the node shows that theory step's diagram and opens it) and, on a first-level
branch, " [L]" to put the branch on the left. Lines starting with # are comments.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ["mega.txt", "industries.txt", "cases.txt"]


def folder(lang):
    d = os.path.join(HERE, "framework" if lang == "en" else "framework_" + lang)
    return d if os.path.isdir(d) else os.path.join(HERE, "framework")


def parse(lang="en"):
    d = folder(lang)
    root, stack = None, []
    for fn in FILES:
        for no, ln in enumerate(open(os.path.join(d, fn), encoding="utf-8").read().split("\n"), 1):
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
                    node["g"] = m.group(1); t = t[:m.start()]; continue
                break
            node["t"] = t
            if lv == 0:
                if root is not None:
                    raise SystemExit("%s:%d second root" % (fn, no))
                root, stack = node, [node]
                continue
            if lv > len(stack):
                raise SystemExit("%s:%d jumps a level" % (fn, no))
            stack[lv - 1].setdefault("k", []).append(node)
            stack[lv:] = [node]
    return root


def count(n):
    return 1 + sum(count(c) for c in n.get("k", []))


def links(n, out=None):
    out = [] if out is None else out
    if n.get("g"):
        out.append(n["g"])
    for c in n.get("k", []):
        links(c, out)
    return out


def section(tree, T):
    data = json.dumps(tree, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    b = T("fw_btns").split("|")
    return (
        '<section class="cheat" id="cheat-frame" data-open="%s" data-of="%s" data-none="%s">'
        '<h1>%s</h1><p class="sub">%s</p>'
        '<div id="fw-bar"><input type="search" id="fw-q" placeholder="%s" aria-label="%s" autocomplete="off"><span id="fw-n"></span>'
        '<span class="fw-sp"></span>'
        '<button type="button" class="qbtn ghost" data-fw="out" title="%s">−</button><button type="button" class="qbtn ghost" data-fw="in" title="%s">+</button>'
        '<button type="button" class="qbtn ghost" data-fw="fit">%s</button><button type="button" class="qbtn ghost" data-fw="all">%s</button>'
        '<button type="button" class="qbtn ghost" data-fw="reset">%s</button><button type="button" class="qbtn ghost" data-fw="fs">%s</button></div>'
        '<div id="fw-stage"><svg id="fw-svg" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s"><g id="fw-vp"></g></svg>'
        '<div id="fw-panel" aria-live="polite"></div><div id="fw-help">%s</div></div>'
        '<script type="application/json" id="fw-data">%s</script></section>'
        % (T("fw_open"), T("fw_of"), T("fw_none"), T("fw_h"), T("fw_sub") % count(tree), T("fw_q"), T("fw_q"),
           b[0], b[1], b[2], b[3], b[4], b[5], T("fw_h"), T("fw_help"), data))


def toc(tree, T):
    o = ['<div class="cheat-toc cfr"><h2>%s</h2><ol><li><a href="#cheat-frame" data-fwb="-1">%s</a></li>' % (T("fw_toc"), T("fw_all"))]
    for i, c in enumerate(tree.get("k", [])):
        o.append('<li><a href="#cheat-frame" data-fwb="%d">%s</a></li>' % (i, c["t"]))
    o.append("</ol></div>")
    return "".join(o)
