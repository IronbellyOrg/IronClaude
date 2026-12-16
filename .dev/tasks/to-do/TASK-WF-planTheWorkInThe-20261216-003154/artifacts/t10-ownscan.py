import re, glob, sys
from pathlib import Path
R = Path(".")
def owners(p):
    d = {}
    for l in (R / p).read_text().splitlines():
        f = l.split("\t")
        if len(f) > 2 and f[0].isdigit(): d[int(f[0])] = f[2]
    return d
old = owners("snapshots/before-handoff-rebuild-15dec/plan/SPLIT-ALL.tsv"); new = owners("plan/SPLIT-ALL.tsv")
changed = {k for k in new if old.get(k) != new[k]}
SAME = re.compile(r"(?i)same owner|both (?:are|have|belong|sit|hold|owned)[^.;]{0,40}(?:owner|[A-Z][a-z]+'s)|owned by (?:Ryan|Clay)|one owner (?:already|holds)|have one owner|the same person|same-owner is not proposed|all (?:three )?have the same owner|both owned by|owners are both")
DIFF = re.compile(r"(?i)different owners?|owners? differ|owners? are different|two owners|the two owners|both owners")
use = new if len(sys.argv) < 2 else old
mode = "NEW" if len(sys.argv) < 2 else "OLD"
bad = []
for f in sorted(glob.glob("xlink/XLINK-*.md")):
    keys = []
    for n, line in enumerate(Path(f).read_text().splitlines(), 1):
        m = re.match(r"### (?:Pair #(\d+) and #(\d+)|Issue (\d+):)", line)
        if m:
            keys = [int(x) for x in m.groups() if x]; continue
        if not (SAME.search(line) or DIFF.search(line)): continue
        if len(keys) == 2 and line.startswith("- **Direction") or len(keys) == 2 and line.startswith("- **Link needed") or len(keys) == 2 and line.startswith("- **Adjustment"):
            segs = [(keys, line)]
        else:
            segs = []
            for seg in re.split(r"(?<=[.;]) (?=#\d)|;; ", line):
                refs = re.findall(r"#(\d+)", seg)
                if len(keys) == 1 and refs: segs.append(([keys[0], int(refs[0])], seg))
                elif len(keys) == 2: segs.append((keys, seg))
        for pk, seg in segs:
            if not all(k in use for k in pk): continue
            if not (set(pk) & changed): continue
            same = use[pk[0]] == use[pk[1]]
            s, d = bool(SAME.search(seg)), bool(DIFF.search(seg))
            if s and not d and not same or d and not s and same:
                bad.append(f"{Path(f).name}:{n} pair {pk} owners {use[pk[0]]}/{use[pk[1]]} says {'SAME' if s else 'DIFFERENT'}: ..." + seg[max(0,(SAME.search(seg) or DIFF.search(seg)).start()-90):][:260])
print(mode, "mismatches:", len(bad))
for b in bad: print(b)
