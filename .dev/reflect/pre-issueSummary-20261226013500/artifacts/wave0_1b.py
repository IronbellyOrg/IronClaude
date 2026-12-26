"""Wave 0.4 input snapshot and Wave 1B coverage numbers for this reflect run (read-only on the repo)."""
import hashlib
import json
import os
import re
import sys

out = sys.argv[1]
pkg = ".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023"
plan = f"{pkg}/TASK-WF-issueSummary-20261226-012023.md"
spec = f"{pkg}/source.md"
ptxt = open(plan).read()
stxt = open(spec).read()
slines = stxt.splitlines()


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


files = [plan, spec]
for tok in re.findall(r"`([^`\s]+)`", ptxt):
    p = re.sub(r":\d+(-\d+)?$", "", tok).rstrip(",.")
    if p.startswith("./"):
        p = f"{pkg}/{p[2:]}"  # a path the plan gives relative to its own package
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
print("tasks", len(T), "plan lines", len(ptxt.splitlines()), "spec lines", len(slines))
for r in ids:
    print(r, [n for n, t in T.items() if re.search(rf"\b{r}\b", t)])

STOP = set(
    "a an the and or but nor of to in on at by for with from into as is are was were be been "
    "being it its that this these those have has had do does did not no will would can could "
    "should may might must shall which who whom whose than then so if while".split()
)


def cw(s):
    return {w for w in re.findall(r"[a-z0-9<>/_-]+", s.casefold()) if w not in STOP}


# Pass 2 rows: the four sentences of spec line 43, the keep-unchanged cell of line 61 and the
# "must" bullets of the regeneration section (lines 93 to 97 and 101), first two sentences each.
sent = [s.strip() for s in re.split(r"(?<=\.)\s+", slines[42]) if s.strip()]
rows = [(43, s) for s in sent] + [(61, slines[60].split("|")[2].strip())]
for n in (93, 94, 95, 96, 97, 101):
    two = re.split(r"(?<=\.)\s+", slines[n - 1].lstrip("- "))[:2]
    rows.append((n, " ".join(two)))
hit = 0
for i, (line, q) in enumerate(rows, 1):
    w = cw(q)
    # the Constraints block counts as part of the plan text every task carries
    ratio, neg = max((len(w & cw(t)) / len(w), -n) for n, t in T.items())
    hit += ratio >= 0.6
    print(f"INF-{i:03d} source.md:{line} ratio {ratio:.3f} task {-neg} :: {q[:150]}")
print("inferred", len(rows), "matched", hit, "union", (len(ids) + hit) / (len(ids) + len(rows)))

# CLAUDE.md byte arithmetic of Task 3
old128 = "`feature/*`, `fix/*`, `docs/*`"
new128 = "work branches (`<login>/issue-<N>[-<words>]`)"
old132 = "Create branch from development: `git checkout -b feature/your-feature`"
new132 = "Work on the branch that came with your Orca worktree (see **Names** below)"
c = open("CLAUDE.md", encoding="utf-8").read()
assert old128 in c and old132 in c
size = len(c.encode())
d = len(new128.encode()) - len(old128.encode()) + len(new132.encode()) - len(old132.encode())
print("CLAUDE.md bytes", size, "delta", d, "after", size + d)
draft = open(f"{pkg}/artifacts/guide-section-draft.md").read()
print("draft words", len(draft.split()))
