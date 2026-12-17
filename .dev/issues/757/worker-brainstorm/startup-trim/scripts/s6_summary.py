"""S6: overview of s5-sessions.jsonl: coverage, models, query sources, agent types, median start-up tokens and median part sizes (chars)."""

import json
import statistics as st
import sys
from collections import Counter, defaultdict

rows = [json.loads(l) for l in open(sys.argv[1])]
print("rows", len(rows), "with s0", sum("s0" in r for r in rows), "with parts", sum("parts" in r for r in rows),
      "norequest", sum(bool(r.get("norequest")) for r in rows), "noshape", sum(bool(r.get("noshape")) for r in rows),
      "missing_blobs>0", sum(r.get("missing_blobs", 0) > 0 for r in rows))
P = [r for r in rows if "parts" in r and not r.get("missing_blobs")]
print("usable", len(P), "main", sum(not r["sub"] for r in P), "sub", sum(r["sub"] for r in P))
print("models", Counter(r.get("model") for r in P).most_common())
print("querySource", Counter(r.get("querySource") for r in P).most_common(15))
print("agentType", Counter(r.get("agentType") for r in P if r["sub"]).most_common(40))
print("shape_other", Counter(k for r in P for k in r.get("shape_other", {})).most_common())


def q(v):
    v = sorted(v)
    return f"n={len(v)} p10={v[len(v)//10]} med={v[len(v)//2]} p90={v[len(v)*9//10]}"


for lab, grp in (("ALL", P), ("main", [r for r in P if not r["sub"]]), ("sub", [r for r in P if r["sub"]])):
    print(f"\n== {lab}: s0 {q([r['s0'] for r in grp])}  chars_tools {q([r['chars_tools'] for r in grp])}  chars_text {q([r['chars_text'] for r in grp])}  n_tools {q([r['n_tools'] for r in grp])}")
    keys = Counter(k for r in grp for k in r["parts"])
    for k, c in sorted(keys.items(), key=lambda kv: -st.median([r["parts"].get(kv[0], 0) for r in grp])):
        vals = [r["parts"].get(k, 0) for r in grp]
        pres = [v for v in vals if v]
        print(f"  {k:45s} present={c:4d} median_all={int(st.median(vals)):7d} median_when_present={int(st.median(pres)):7d} max={max(vals)}")
