"""Wave 0.4 input snapshot and Wave 1B coverage numbers for this reflect run (read-only on the repo)."""
import hashlib
import json
import os
import re
import sys

out = sys.argv[1]
pkg = ".dev/tasks/to-do/TASK-WF-issueSummary-20261226-003123"
plan = f"{pkg}/TASK-WF-issueSummary-20261226-003123.md"
spec = f"{pkg}/source.md"
ptxt = open(plan).read()
stxt = open(spec).read()
slines = stxt.splitlines()


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


files = [plan, spec]
for tok in re.findall(r"`([^`\s]+)`", ptxt):
    p = re.sub(r":\d+(-\d+)?$", "", tok).rstrip(",.")
    if "/" in p and os.path.isfile(p) and p not in files:
        files.append(p)
fl = sorted((p, sha(p)) for p in files)
tree = hashlib.sha256(json.dumps(fl).encode()).hexdigest()
if "--check" not in sys.argv:
    with open(f"{out}/artifacts/input-snapshot.yaml", "w") as f:
        f.write(f"input_tree_sha256: {tree}\nfile_count: {len(fl)}\nfile_list:\n")
        for p, h in fl:
            f.write(f"  - path: {p}\n    sha256: {h}\n")
print("tree", tree, "files", len(fl))
print("tasklist", sha(plan))
print("spec", sha(spec))

ids = sorted(set(re.findall(r"\bREQ-\d+\b", stxt)))
parts = re.split(r"(?m)^## Task (\d+):", ptxt)
T = {int(parts[i]): parts[i + 1] for i in range(1, len(parts), 2)}
print("tasks", len(T))
for r in ids:
    print(r, [n for n, t in T.items() if re.search(rf"\b{r}\b", t)])

STOP = set(
    "a an the and or but nor of to in on at by for with from into as is are was were be been "
    "being it its that this these those have has had do does did not no will would can could "
    "should may might must shall which who whom whose than then so if while".split()
)


def cw(s):
    return {w for w in re.findall(r"[a-z0-9<>/_-]+", s.casefold()) if w not in STOP}


# Pass 2 rows: the four sentences of spec line 43 and the keep-unchanged cell of line 61.
sent = [s.strip() for s in re.split(r"(?<=\.)\s+", slines[42]) if s.strip()]
rows = [(43, s) for s in sent] + [(61, slines[60].split("|")[2].strip())]
for i, (line, q) in enumerate(rows, 1):
    w = cw(q)
    ratio, neg = max((len(w & cw(t)) / len(w), -n) for n, t in T.items())
    print(f"INF-{i:03d} source.md:{line} ratio {ratio:.3f} task {-neg} :: {q}")
