"""Render every figure of one content or cases module into a grid page and screenshot it.

    python3 build/preview.py u03            -> previews/u03.png (+ .html)
    python3 build/preview.py cases_a        -> previews/cases_a.png
Open the PNG to check that no text overflows its box or overlaps another label.
"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import load

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def figures(mod):
    out = []
    if hasattr(mod, "CHAPTERS"):
        for ci, ch in enumerate(mod.CHAPTERS, 1):
            out.append(("%d.%d mini: %s" % (mod.N, ci, ch["title"]), ch["mini"], 200))
            for si, st in enumerate(ch["steps"], 1):
                for k in ("fig", "fig2", "sm_fig"):
                    if st.get(k):
                        out.append(("%d.%d.%d %s: %s" % (mod.N, ci, si, k, st.get({"fig": "ft", "fig2": "ft2"}.get(k, ""), st["title"])), st[k], 640))
                for fi, f in enumerate(st.get("figs", []), 1):
                    f = f if isinstance(f, dict) else {"t": f[0], "fig": f[1]}
                    out.append(("%d.%d.%d slide %d: %s" % (mod.N, ci, si, fi + 1, f.get("t", "")), f["fig"], 640))
        big = getattr(mod, "SM_BIG", None)
        if big and big.get("fig"):
            out.append(("SM_BIG", big["fig"], 640))
    for c in getattr(mod, "CASES", []):
        blob = " ".join([" ".join(c.get("context", []))] + [e["html"] for e in c.get("exhibits", [])] +
                        [q.get("answer", "") + q.get("stem", "") for q in c["questions"]])
        for i, sv in enumerate(re.findall(r"<svg.*?</svg>", blob, re.S)):
            out.append(("%s fig %d" % (c["id"], i + 1), sv, 640))
    return out


def main():
    args = sys.argv[1:]
    lang = "en"
    if "--lang" in args:
        i = args.index("--lang"); lang = args[i + 1]; del args[i:i + 2]
    name = args[0]
    sub = "content" if re.match(r"u\d\d$", name) else "cases"
    if lang != "en":
        sub += "_" + lang
        name_out = name + "_" + lang
    else:
        name_out = name
    mod = load(os.path.join(HERE, sub, name + ".py"))
    figs = figures(mod)
    cards = "".join('<div class="c" style="width:%dpx"><p>%s</p>%s</div>' % (w * (2 if w == 200 else 1), t, sv) for t, sv, w in figs)
    html = ('<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">'
            '<style>body{font:13px Inter,sans-serif;margin:16px;background:#eef1f5;display:flex;flex-wrap:wrap;gap:14px;align-items:flex-start}'
            '.c{background:#fff;border:1px solid #c3ccd9;padding:8px}.c p{margin:0 0 6px;color:#576274}.c svg{width:100%;height:auto;display:block}</style>' + cards)
    os.makedirs(os.path.join(HERE, "previews"), exist_ok=True)
    hp = os.path.join(HERE, "previews", name_out + ".html")
    open(hp, "w", encoding="utf-8").write(html)
    png = hp[:-5] + ".png"
    # height estimate: generous; Chrome crops nothing below the window, so size it big
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", "--window-size=1400,%d" % max(900, 330 * len(figs)),
                    "--virtual-time-budget=3000", "--screenshot=" + png, "file://" + hp], capture_output=True)
    print("%d figures -> %s" % (len(figs), png))


if __name__ == "__main__":
    main()
