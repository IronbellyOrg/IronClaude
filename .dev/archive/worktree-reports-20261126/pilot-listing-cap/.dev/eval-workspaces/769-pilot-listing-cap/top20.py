"""Top-20 most-called listed entries (unique Skill call ids, from the startup-trim call file) and whether each keeps a description.
Usage: uv run python top20.py <baseline.measure.json> <variant.measure.json>"""
import collections
import json
import re
import sys

CALLS = "/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/757/worker-brainstorm/startup-trim/3-skills-listing/scripts/skillcalls-unique-ids.txt"
c = collections.Counter()
for l in open(CALLS):
    m = re.search(r'"skill":"([^"]+)"', l)
    if m:
        c[m.group(1)] += 1
base, var = (json.load(open(f)) for f in sys.argv[1:3])
listed = set(base["names"])
top = [(n, k) for n, k in c.most_common() if n in listed][:20]
kept = 0
for n, k in top:
    b, v = n in base["with_desc"], n in var["with_desc"]
    kept += v
    print(f"{n:34} calls={k:4} desc_base={b!s:5} desc_variant={v}")
print("top20 with description in variant:", kept, "of 20")
