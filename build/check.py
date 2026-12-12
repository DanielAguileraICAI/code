"""Validate content and case modules before building.

    python3 build/check.py u03 u04          # theory units
    python3 build/check.py cases_new_a      # case modules
    python3 build/check.py                  # everything
"""
import glob, os, re, sys
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import load, strip_tags

errs, warns = [], []


def E(m): errs.append(m)
def W(m): warns.append(m)


def check_svg(where, sv, w=None, h=None):
    try:
        root = ET.fromstring(sv)
    except ET.ParseError as e:
        E("%s: SVG is not valid XML (%s)" % (where, e)); return
    vb = root.get("viewBox", "")
    if w and not vb.startswith("0 0 %d " % w):
        E("%s: viewBox should be 0 0 %d ... (got %s)" % (where, w, vb))
    if h and vb != "0 0 %d %d" % (w, h):
        E("%s: viewBox should be 0 0 %d %d (got %s)" % (where, w, h, vb))
    if not root.get("aria-label"):
        E("%s: SVG needs an aria-label" % where)


def check_html(where, s):
    for tag in ("p", "b", "i", "ul", "ol", "li", "table", "div", "h4", "code", "details"):
        o = len(re.findall(r"<%s[\s>]" % tag, s)); c = s.count("</%s>" % tag)
        if o != c:
            E("%s: <%s> opened %d times, closed %d" % (where, tag, o, c))
    if re.search(r"[A-Za-z]—[A-Za-z]", s):
        W("%s: em dash between words (prefer a colon, comma or brackets)" % where)


def check_unit(m, ids):
    n = m.N
    for k in ("TITLE", "SHORT", "INTRO", "KEYWORDS", "CHAPTERS"):
        if not hasattr(m, k): E("u%02d: missing %s" % (n, k))
    for ci, ch in enumerate(m.CHAPTERS, 1):
        w = "u%02d ch %d" % (n, ci)
        for k in ("title", "mini", "gl", "steps"):
            if k not in ch: E("%s: missing %s" % (w, k))
        check_svg(w + " mini", ch["mini"], 200, 110)
        if len(strip_tags(ch.get("gl", ""))) > 140: W("%s: glance line long (%d chars)" % (w, len(ch["gl"])))
        for si, st in enumerate(ch["steps"], 1):
            ws = "%s step %d (%s)" % (w, si, st.get("id"))
            for k in ("id", "title", "kp", "fig", "cap", "how", "sm", "rule"):
                if not st.get(k): E("%s: missing %s" % (ws, k))
            if not st["id"].startswith("u%d-" % n): E("%s: id must start with u%d-" % (ws, n))
            if st["id"] in ids: E("%s: duplicate id" % ws)
            ids.add(st["id"])
            for k in ("fig", "fig2", "sm_fig"):
                if st.get(k): check_svg(ws + " " + k, st[k], 640)
            for k in ("kp", "trap", "more", "cap"):
                if st.get(k): check_html(ws + " " + k, st[k])
            for p in st.get("how", []): check_html(ws + " how", p)
    for k, (q, a) in enumerate(getattr(m, "EXS", []), 1):
        check_html("u%02d EXS %d" % (n, k), q + a)
    # links to anchors are checked after the full build (tools/test)


def check_cases(name, m, ids):
    for c in m.CASES:
        w = "%s %s" % (name, c.get("id"))
        for k in ("id", "kind", "title", "top", "questions"):
            if k not in c: E("%s: missing %s" % (w, k))
        if c["kind"] not in ("course", "new"): E("%s: kind must be course or new" % w)
        if c["kind"] == "new" and not c["id"].startswith("qz-n"): E("%s: new cases need ids starting qz-n" % w)
        if c["kind"] == "course" and not c["id"].startswith("qz-c"): E("%s: course cases need ids starting qz-c" % w)
        if c["id"] in ids: E("%s: duplicate id" % w)
        ids.add(c["id"])
        tot = sum(q["pts"] for q in c["questions"])
        for p in c.get("context", []): check_html(w + " context", p)
        for ex in c.get("exhibits", []):
            check_html(w + " exhibit", ex["html"])
            for sv in re.findall(r"<svg.*?</svg>", ex["html"], re.S): check_svg(w + " exhibit svg", sv)
        for k, q in enumerate(c["questions"], 1):
            wq = "%s Q%d" % (w, k)
            for f in ("pts", "topic", "stem"):
                if f not in q: E("%s: missing %s" % (wq, f))
            if q.get("opts"):
                nok = sum(1 for _, ok in q["opts"] if ok)
                if not q.get("multiple") and nok != 1: E("%s: single choice needs exactly one right option" % wq)
                if not q.get("why"): E("%s: needs why" % wq)
            elif not q.get("answer"): E("%s: open question needs an answer" % wq)
            check_html(wq, q.get("stem", "") + q.get("answer", "") + q.get("why", ""))
        print("  %s: %d questions, %.2f points" % (c["id"], len(c["questions"]), tot))


def main():
    names = sys.argv[1:]
    if not names:
        names = [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(HERE, "content", "u[0-9][0-9].py")))]
        names += [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(HERE, "cases", "*.py"))) if not os.path.basename(f).startswith("_")]
    ids, cids = set(), set()
    for nm in names:
        if re.match(r"u\d\d$", nm):
            m = load(os.path.join(HERE, "content", nm + ".py"))
            check_unit(m, ids)
            print("%s: %d chapters, %d steps, %d worked examples" % (nm, len(m.CHAPTERS), sum(len(c["steps"]) for c in m.CHAPTERS), len(getattr(m, "EXS", []))))
        else:
            m = load(os.path.join(HERE, "cases", nm + ".py"))
            print("%s: %d cases" % (nm, len(m.CASES)))
            check_cases(nm, m, cids)
    for w in warns: print("WARN", w)
    for e in errs: print("ERROR", e)
    print("OK" if not errs else "%d errors" % len(errs))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
