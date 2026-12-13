"""Link every practice question to the theory step that teaches it.

The link feeds the practice bank: the "Where is this in the theory?" help, the key's source line and the per-unit
filters and bars. Case questions carry a topic but no step id, so the step is derived here and the case files stay
untouched:

1. an explicit ``step`` field on the question, if a writer adds one later;
2. the ordered topic rules below (first match wins);
3. otherwise the best word match of topic and stem against the steps of the case's units (then of every unit);
4. otherwise the answer pyramid (1.3), which teaches how to write any case answer.
"""
import re

# (regex on the lower-case topic, step id); order matters: the more specific patterns come first
RULES = [
    (r"integrating question", "u1-answer"),
    (r"three levels of strategy", "u1-levels"),
    (r"where are we now", "u1-process"),
    (r"entry mode", "u9-entry"),
    (r"internationali[sz]ation matrix|placing the countries|international strateg", "u9-matrix"),
    (r"\badding\b", "u9-adding"),
    (r"\bcage\b", "u9-cage"),
    (r"\b7s\b", "u10-7s"),
    (r"balanced scorecard", "u10-bsc"),
    (r"leadership and governance", "u10-leadership"),
    (r"planning and control|control systems|responsibility centre", "u10-control"),
    (r"structure follows strategy", "u10-structure"),
    (r"change management|lewin", "u10-change"),
    (r"pestel", "u3-pestel"),
    (r"five forces", "u3-five-forces"),
    (r"competitive position", "u3-groups"),
    (r"vrio|resources and capabilities", "u4-vrio"),
    (r"value chain", "u4-value-chain"),
    (r"\bbcg\b", "u4-bcg"),
    (r"mckinsey/ge|\bge matrix", "u4-ge"),
    (r"\badl\b|arthur d", "u4-adl"),
    (r"bowman", "u6-bowman"),
    (r"blue ocean", "u6-blue-ocean"),
    (r"generic strateg|competitive strategy", "u6-generic"),
    (r"cost leadership", "u6-sources"),
    (r"life cycle", "u6-life-cycle"),
    (r"break-even|options a(, b)? and [bc] in numbers", "u5-breakeven"),
    (r"operating leverage", "u5-dol"),
    (r"profit tree", "u5-profit-tree"),
    (r"synerg|acquisition premium|valuation multiple|integration risk", "u7-ma"),
    (r"\bnpv\b|payback", "u5-npv"),
    (r"unit economics|\bcac\b|\bltv\b|churn", "u5-unit-economics"),
    (r"regulation and the numbers", "u11-logistics"),
    (r"buy, integrate or substitute|vertical integration|transaction cost", "u7-integration"),
    (r"ansoff|growth logic", "u7-ansoff"),
    (r"diversification", "u7-diversification"),
    (r"restructuring", "u7-restructuring"),
    (r"alliance|organic growth", "u7-modes"),
    (r"mit cisr|digital business model", "u8-dbm"),
    (r"platforms and ecosystems|platform", "u8-platforms"),
    (r"materiality|\besg\b", "u8-esg"),
    (r"emission scope|circular economy|decarboni", "u8-circular"),
    (r"hr cycle|hire to retire", "u8-hr-cycle"),
    (r"appraisal|performance", "u8-performance"),
    (r"lean startup|\bmvp\b|pivot", "u2-lean"),
    (r"business model canvas|is elbulli a business", "u2-bmc"),
    (r"stakeholder", "u2-stakeholders"),
    (r"mission|vision|purpose|where to go and how", "u2-mvv"),
]

STOP = set("""a an the and or of to in on for by with from at as is are be was were it its this that these those which what who how why
when where whether than then there their they them you your we our not no do does did can could should would will may might more most
less least each every any all both one two three four five six case company question exhibit exhibits answer using use explain give
write board option options numbers per about into over under between after before also only just very new same other""".split())


def _words(s):
    s = re.sub(r"<[^>]+>", " ", s or "").lower()
    return [w for w in re.findall(r"[a-z][a-z0-9'’-]+", s) if w not in STOP and len(w) > 2]


def index(units, strip_tags):
    """step id -> dict(unit, num, title, words): the step's number as shown in Theory (3.3.1) and its chapter title."""
    out = {}
    for u in units:
        for ci, ch in enumerate(u.CHAPTERS, 1):
            for si, st in enumerate(ch["steps"], 1):
                title = strip_tags(ch["title"]) if len(ch["steps"]) == 1 else strip_tags(st["title"])
                blob = " ".join([strip_tags(ch["title"]), strip_tags(st["title"]), st.get("kp", "") if isinstance(st.get("kp"), str) else " ".join(st.get("kp") or []),
                                 st.get("rule", ""), " ".join(st.get("sm", []))])
                out[st["id"]] = dict(unit=u.N, num="%d.%d.%d" % (u.N, ci, si), title=re.sub(r"\s+", " ", title).strip(), words=set(_words(blob)))
    return out


def step_for(case, q, idx):
    """(step id, how) for one question; how is 'field', 'rule', 'text' or 'default'."""
    if q.get("step") in idx:
        return q["step"], "field"
    t = re.sub(r"<[^>]+>", "", q.get("topic", "")).lower()
    for pat, sid in RULES:
        if sid in idx and re.search(pat, t):
            return sid, "rule"
    tw, sw = _words(q.get("topic", "")), _words(q.get("stem", ""))
    tops = {int(x) for x in case.get("top", []) if str(x).isdigit()}

    def best(pool):
        sc = {}
        for sid in pool:
            ws = idx[sid]["words"]
            sc[sid] = 3 * sum(1 for w in tw if w in ws) + sum(1 for w in sw if w in ws)
        sid = max(sorted(sc), key=lambda k: sc[k]) if sc else None
        return sid if sid and sc[sid] >= 3 else None

    sid = best([s for s in idx if idx[s]["unit"] in tops]) or best(list(idx))
    if sid:
        return sid, "text"
    return ("u1-answer" if "u1-answer" in idx else next(iter(idx), None)), "default"
