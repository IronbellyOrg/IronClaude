"""Differential owner-sentence check. For every story of stories.json (the old copy in snapshots/before-handoff-rebuild-15dec with the old owners of
that snapshot's plan/SPLIT-ALL.tsv, and the rebuilt copy with the new owners) collect every sentence of every text field that claims 'Same owner',
'Different owners', 'Owners differ', 'both are X's' or 'owners are both', judge it against the owners of the stories it names (the story itself and the
#numbers in the sentence), and print the sentences that are judged wrong in the rebuilt copy and were not already judged wrong in the old copy. Run from the planning folder."""
import json, re, sys
from pathlib import Path
R = Path(".")
S = R / "snapshots/before-handoff-rebuild-15dec"
def owners(p):
    d = {}
    for l in p.read_text().splitlines():
        f = l.split("\t")
        if f[0].isdigit(): d[int(f[0])] = f[2]
    return d
DIFF = re.compile(r"(?i)different owners?|owners? differ"); SAME = re.compile(r"(?i)same owner|both are (?:Ryan|Clay|William)'s|owners are both|both belong to|have the same owner")
def texts(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from texts(x)
    elif isinstance(o, dict):
        for v in o.values(): yield from texts(v)
CNT = [0, 0]   # claim sentences found, claim sentences judged (two or more known stories)
def wrong(stories, own):
    out = {}
    CNT[0] = CNT[1] = 0
    for s in stories:
        for t in texts(s):
            hm = re.match(r"\S*#(\d+) \((?:Ryan|Clay|William|Leandro|Other)", t)   # a connected row starts with its partner: "IronClaude#961 (Ryan, Iteration 4): ..."
            hdr = [int(hm.group(1))] if hm else []
            for sent in re.split(r"(?<=[.;]) (?=[A-Z#|])| \| ", t):
                d, m = bool(DIFF.search(sent)), bool(SAME.search(sent))
                if d == m: continue
                CNT[0] += 1
                keys = [s["key"]] + hdr + [int(x) for x in re.findall(r"#(\d+)", sent) if int(x) in own and int(x) != s["key"]]
                keys = [k for k in dict.fromkeys(keys) if k in own]
                if len(keys) < 2: continue
                ow = {own[k] for k in keys}
                CNT[1] += 1
                if (d and len(ow) == 1) or (m and len(ow) > 1): out[(s["key"], sent.strip())] = sorted(ow)
    return out
old = wrong(json.loads((S / "plan/work-map/iteration-4/stories.json").read_text()), owners(S / "plan/SPLIT-ALL.tsv")); c_old = tuple(CNT)
new = wrong(json.loads((R / "plan/work-map/iteration-4/stories.json").read_text()), owners(R / "plan/SPLIT-ALL.tsv")); c_new = tuple(CNT)
fresh = {k: v for k, v in new.items() if k not in old}
print(f"claim sentences found and judged: old copy {c_old}, rebuilt copy {c_new}")
print(f"judged wrong in the old copy: {len(old)}; in the rebuilt copy: {len(new)}; new in the rebuilt copy: {len(fresh)}")
for (k, sent), ow in sorted(fresh.items()): print(f"NEW #{k} owners {ow}: ...{sent[:300]}")
sys.exit(1 if fresh else 0)
