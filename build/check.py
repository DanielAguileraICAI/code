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
from working import verify

LANG = "en"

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
            for k in ("id", "title", "kp", "fig", "cap", "sm", "rule"):
                if not st.get(k): E("%s: missing %s" % (ws, k))
            if not st.get("how") and not st.get("pts"): E("%s: missing how or pts" % ws)
            for a, b in st.get("pts", []): check_html(ws + " pts", a + " " + b)
            if st.get("case"):
                for p in st["case"].get("ctx", []): check_html(ws + " case", p)
                if not any(isinstance(f, dict) and f.get("case") for f in st.get("figs", [])): E("%s: case block with no case figures" % ws)
            if not st["id"].startswith("u%d-" % n): E("%s: id must start with u%d-" % (ws, n))
            if st["id"] in ids: E("%s: duplicate id" % ws)
            ids.add(st["id"])
            for k in ("fig", "fig2", "sm_fig"):
                if st.get(k): check_svg(ws + " " + k, st[k], 640)
            if not st.get("ft"): W("%s: the main figure has no title (ft)" % ws)
            elif len(strip_tags(st["ft"])) > 70: W("%s: figure title long (%d chars)" % (ws, len(strip_tags(st["ft"]))))
            if st.get("fig2") and not st.get("ft2"): W("%s: fig2 has no title (ft2)" % ws)
            xs = st.get("figs", [])
            for fi, f in enumerate(xs, 1):
                f = f if isinstance(f, dict) else {"t": f[0], "fig": f[1], "cap": f[2] if len(f) > 2 else ""}
                if not f.get("t"): E("%s: figs[%d] has no title" % (ws, fi))
                if not f.get("fig"): E("%s: figs[%d] has no svg" % (ws, fi))
                else: check_svg("%s figs[%d]" % (ws, fi), f["fig"], 640)
                if f.get("cap"): check_html("%s figs[%d] cap" % (ws, fi), f["cap"])
            if not st.get("fig2") and not xs: W("%s: only one figure (add a backup slide in figs)" % ws)
            for nm, sd in [("side", st.get("side"))] + [("figs[%d] side" % (fi + 1), (f.get("side") if isinstance(f, dict) else None)) for fi, f in enumerate(xs)]:
                if sd is None: continue
                if not isinstance(sd, (list, tuple)) or not 1 <= len(sd) <= 4: E("%s: %s must be a list of 1 to 4 short notes" % (ws, nm)); continue
                for x in sd:
                    check_html("%s %s" % (ws, nm), x)
                    if len(strip_tags(x)) > 170: W("%s: %s note long (%d chars)" % (ws, nm, len(strip_tags(x))))
            for k in ("kp", "trap", "more", "cap"):
                if st.get(k): check_html(ws + " " + k, st[k])
            for p in st.get("how", []): check_html(ws + " how", p)
    for k, (q, a) in enumerate(getattr(m, "EXS", []), 1):
        check_html("u%02d EXS %d" % (n, k), q + a)
    # links to anchors are checked after the full build (tools/test)


def check_text(w, s):
    if "·" in s: E("%s: a middle dot" % w)
    if re.search(r"<(i|em)[\s>]", s): E("%s: italics" % w)


def check_cases(name, m, ids):
    for c in m.CASES:
        check_text("%s %s" % (name, c.get("id")), repr(c))
        w = "%s %s" % (name, c.get("id"))
        for k in ("id", "kind", "title", "top", "questions"):
            if k not in c: E("%s: missing %s" % (w, k))
        if c["kind"] not in ("course", "new"): E("%s: kind must be course or new" % w)
        if c["kind"] == "new" and not c["id"].startswith("qz-n"): E("%s: new cases need ids starting qz-n" % w)
        if c["kind"] == "course" and not c["id"].startswith("qz-c"): E("%s: course cases need ids starting qz-c" % w)
        if c["id"] in ids: E("%s: duplicate id" % w)
        ids.add(c["id"])
        # the card of the practice case selector (code.js): a case-book entry, short and in the same shape for every case
        card = c.get("card") or {}
        if not (card.get("type") and card.get("brief")): E("%s: needs card=dict(type=..., brief=...) for the case selector" % w)
        if c.get("context") and not (card.get("sector") and card.get("ask")): E("%s: a case card needs its sector and key question (ask)" % w)
        if len(card.get("brief", "").split()) > 35: E("%s: the card briefing is over 35 words" % w)
        if any("·" in str(v) for v in card.values()): E("%s: a middle dot in the card" % w)
        tot = sum(q["pts"] for q in c["questions"])
        for p in c.get("context", []): check_html(w + " context", p)
        if c.get("doc") and not c["doc"].get("title"): E("%s: doc needs a title" % w)
        if c.get("doc"):
            for p in c.get("context", []):
                for tbl in re.findall(r"<table.*?</table>", p, re.S): check_html(w + " context table", tbl)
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
            # numeric workings (working.py): every "=" in a calc block must be true arithmetic
            for b in verify(q.get("answer", "") + q.get("why", ""), LANG): E("%s: calc line does not add up: %s" % (wq, b))
            for blk in re.findall(r'<div class="calc">(.*?)</div>', q.get("answer", "") + q.get("why", ""), re.S):
                for ln in blk.split("\n"):
                    if len(strip_tags(ln)) > 72: E("%s: calc line over 72 characters (split it): %s" % (wq, strip_tags(ln)))
            if '<div class="calc">' in q.get("answer", "") and '<ol class="wk">' not in q.get("answer", ""):
                E("%s: a calc block outside WORK(STEP(...))" % wq)
        print("  %s: %d questions, %.2f points" % (c["id"], len(c["questions"]), tot))


def main():
    args = sys.argv[1:]
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1]; del args[i:i + 2]
    global LANG
    LANG = lang
    cdir, kdir = ("content", "cases") if lang == "en" else ("content_" + lang, "cases_" + lang)
    if "--kdir" in args:   # a staging folder of case modules, e.g. --kdir cases_next
        i = args.index("--kdir"); kdir = args[i + 1]; del args[i:i + 2]
    names = args
    if not names:
        names = [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(HERE, cdir, "u[0-9][0-9].py")))]
        names += [os.path.basename(f)[:-3] for f in sorted(glob.glob(os.path.join(HERE, kdir, "*.py"))) if not os.path.basename(f).startswith("_")]
    ids, cids = set(), set()
    for nm in names:
        if re.match(r"u\d\d$", nm):
            m = load(os.path.join(HERE, cdir, nm + ".py"))
            check_unit(m, ids)
            print("%s: %d chapters, %d steps, %d worked examples" % (nm, len(m.CHAPTERS), sum(len(c["steps"]) for c in m.CHAPTERS), len(getattr(m, "EXS", []))))
        else:
            m = load(os.path.join(HERE, kdir, nm + ".py"))
            print("%s: %d cases" % (nm, len(m.CASES)))
            check_cases(nm, m, cids)
    if not args:   # the exam playbook (playbook/pb_*.py), both languages in each card
        import playbook_render
        sids = {st["id"] for f in glob.glob(os.path.join(HERE, "content", "u[0-9][0-9].py")) for ch in load(f).CHAPTERS for st in ch["steps"]}
        pb = playbook_render.load_entries(load)
        for e in playbook_render.validate(pb, sids): E(e)
        print("playbook: %d cards" % len(pb))
    for w in warns: print("WARN", w)
    for e in errs: print("ERROR", e)
    print("OK" if not errs else "%d errors" % len(errs))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
