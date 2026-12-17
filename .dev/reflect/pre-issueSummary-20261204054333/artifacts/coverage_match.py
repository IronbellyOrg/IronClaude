"""Deterministic containment matcher (refs/coverage-mapping.md, D13). No LLM, pure string arithmetic.

usage: coverage_match.py <inferred.json> <tasklist.md> <source.md>
Verifies each quote appears verbatim on its cited source line, then matches it to a single task
by case-folded stopword-stripped content-word containment >= 0.6.
"""
import json
import re
import sys

STOP = set(
    "a an the and or but nor of in on at to for from by with without as is are was were be been being "
    "it its this that these those not no than then so up out into over per via can should must may will "
    "shall do does did has have had also".split()
)


def words(text):
    toks = re.findall(r"[a-z0-9][a-z0-9'_-]*", text.casefold())
    return {t for t in toks if t not in STOP}


inf = json.load(open(sys.argv[1]))
tasks = []
cur = None
for line in open(sys.argv[2]).read().splitlines():
    m = re.match(r"^## Task (\d+):", line)
    if m:
        cur = {"id": int(m.group(1)), "text": line}
        tasks.append(cur)
    elif re.match(r"^## ", line):
        cur = None
    elif cur is not None:
        cur["text"] += "\n" + line
src = open(sys.argv[3]).read().splitlines()
rows = []
for r in inf:
    verbatim = r["quote"] in src[r["line"] - 1]
    w = words(r["quote"])
    best = (0.0, None)
    for t in tasks:
        ratio = len(w & words(t["text"])) / len(w) if w else 0.0
        if ratio > best[0]:
            best = (ratio, t["id"])
    matched = best[0] >= 0.6
    rows.append(
        {
            "id": r["id"],
            "line": r["line"],
            "verbatim": verbatim,
            "best_task": best[1],
            "ratio": round(best[0], 4),
            "match_method": "containment" if matched else "none",
        }
    )
total = len(rows)
matched_n = sum(1 for r in rows if r["match_method"] == "containment")
out = {
    "rows": rows,
    "inferred_count": total,
    "parsed_count": 0,
    "matched_count": matched_n,
    "coverage_pct_union": round(matched_n / total, 4) if total else None,
    "unmapped_requirements_union": [r["id"] for r in rows if r["match_method"] == "none"],
    "all_quotes_verbatim": all(r["verbatim"] for r in rows),
}
print(json.dumps(out, indent=1))
