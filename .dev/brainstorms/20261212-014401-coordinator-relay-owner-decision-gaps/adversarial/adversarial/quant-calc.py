"""Deterministic quantitative metrics for base selection (SR, DC, SC) and keyword RC.
Run: uv run --no-project python -I quant-calc.py   (reads blind/variant-{A,B,C}.md)"""
import re, pathlib
V = {k: pathlib.Path(f"blind/variant-{k}.md").read_text() for k in "ABC"}
VAGUE = re.compile(r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.|best practices|industry standard)\b", re.I)
# RC: 7 open questions + 4 success criteria of the seed brief, keyword sets (all keywords of a group must appear)
RC_ITEMS = {
 "Q1 where limit written": [["relay limit", "recording bullet", "scope bullet", "beside clause"]],
 "Q2 date or time": [["date"], ["time"]],
 "Q3 recording agent": [["resume", "resumed"], ["record"]],
 "Q4 rebind/former": [["rebind", "former", "previous coordinator"]],
 "Q5 generic quote": [["generic", "short answer", "bare", "\"yes\""]],
 "Q6 doc-only edits": [["architecture reference", "how-we-work"]],
 "Q7 checkable ownership": [["owns", "owning", "owner"], ["route", "run-binding", "run binding", "mailbox", "dispatched its task"]],
 "SC1 REQ-1078001 / pins": [["pin"], ["mirror"]],
 "SC2 quotable WC-3 sentence": [["verbatim", "exact new", "exact sentence"]],
 "SC3 same in every place": [["ledger.md"], ["qa.md"]],
 "SC4 coordinator procedure": [["freeze", "item 3", "pre-resume"]],
}
def rc(t):
    tl = t.lower(); hit = 0
    for groups in RC_ITEMS.values():
        if all(any(k in tl for k in g) for g in groups): hit += 1
    return hit, len(RC_ITEMS)
def sr(t):
    body = "\n".join(l for l in t.splitlines() if not l.startswith("#"))
    concrete = len(re.findall(r"`[^`]+`", body)) + len(re.findall(r":\d{1,4}\b", body)) + len(re.findall(r"\b\d{4}-\d{2}-\d{2}\b", body)) + len(re.findall(r"\bREQ-\d+\b", body))
    vague = len(VAGUE.findall(body))
    return concrete, vague, concrete / (concrete + vague)
def dc(t):
    defs_req = set(re.findall(r"\bREQ-(\d+)", "\n".join(re.findall(r"\*\*REQ-(\d+)[^\n]*", t))))
    defs_req = set(re.findall(r"\*\*REQ-(\d+)", t)) or defs_req
    defs_sec = set(re.findall(r"^## (\d+)\.", t, re.M))
    refs_req = re.findall(r"\bREQ-(\d+)\b", t)
    refs_sec = re.findall(r"\b[Ss]ection (\d+)\b", t)
    total = len(refs_req) + len(refs_sec)
    resolved = sum(1 for r in refs_req if r in defs_req) + sum(1 for r in refs_sec if r in defs_sec)
    return resolved, total
for k, t in V.items():
    h, n = rc(t); c, v, s = sr(t); r, tot = dc(t)
    sec = len(re.findall(r"^## ", t, re.M))
    print(f"{k}: words={len(t.split())} RC={h}/{n}={h/n:.3f} SR concrete={c} vague={v} SR={s:.3f} DC={r}/{tot}={(r/tot if tot else 1):.3f} H2={sec}")
