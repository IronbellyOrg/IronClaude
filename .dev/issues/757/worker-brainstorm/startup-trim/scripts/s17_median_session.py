"""S17: composition of a median session: sessions whose start-up tokens are within 2% of the fleet median,
group means (same groups and ratios as s13), sum and residual. Prints a markdown table."""

import json
import statistics as st
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from s10_aggregate import fine_parts  # noqa: E402
from s13_final import GROUPS  # noqa: E402

rows = [json.loads(l) for l in open(sys.argv[1])]
cal = json.load(open(sys.argv[2]))
rows = [r for r in rows if "parts" in r and not r.get("missing_blobs") and r.get("s0")]
med = st.median(r["s0"] for r in rows)
sel = [r for r in rows if abs(r["s0"] - med) <= 0.02 * med]
ratio = lambda m: (cal.get(m) or {}).get("chars_per_token_overall_median") or (2.72 if str(m).startswith("claude") else 4.4)
acc = defaultdict(float)
for r in sel:
    k = ratio(r.get("model"))
    fp = fine_parts(r)
    if r["sub"] and str(r.get("querySource", "")).startswith("agent:custom") and len(r.get("sys_blocks", [])) > 1:
        body = sum(r["sys_blocks"][1:])
        fp["system_prompt"] -= body
        fp["agent_body"] = body
    tot = 0
    for key, c in fp.items():
        g = next(name for name, m in GROUPS if m(key))
        acc[g] += c / k / len(sel)
        tot += c / k
    acc["Residual"] += (r["s0"] - tot) / len(sel)
print(f"fleet median {med:.0f}; sessions within 2%: {len(sel)} (main {sum(not r['sub'] for r in sel)}, sub {sum(r['sub'] for r in sel)}); "
      f"Claude-model share {sum(str(r.get('model','')).startswith('claude') for r in sel)/len(sel):.0%}; mean start-up {st.mean(r['s0'] for r in sel):.0f}")
print("| Part | Mean tokens in a median session |\n|---|---|")
for g, v in sorted(acc.items(), key=lambda kv: -kv[1]):
    if abs(v) >= 50:
        print(f"| {g} | {v:,.0f} |")
small = sum(v for g, v in acc.items() if abs(v) < 50)
print(f"| All parts under 50 tokens | {small:,.0f} |")
print(f"| **Sum (equals the mean start-up of these sessions)** | **{sum(acc.values()):,.0f}** |")
