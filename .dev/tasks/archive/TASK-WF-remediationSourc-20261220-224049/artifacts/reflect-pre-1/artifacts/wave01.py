"""Reflect UC-1 wave 0 and wave 1B helper: input tree hash, two-pass requirement map, containment match.

Deterministic: regex Pass 1, quote-pinned Pass 2 rows chosen by line number, string-arithmetic matching.
Run from the repository root: uv run --no-project python <this file> <package dir> <output dir>
"""

import hashlib
import json
import re
import sys
from pathlib import Path

pkg = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
repo = Path.cwd().resolve()
spec = pkg / "source.md"
plan = next(pkg.glob("TASK-WF-*.md"))
spec_lines = spec.read_text().splitlines()
plan_text = plan.read_text()

# ---- Step 0.4: input tree (spec, tasklist, files the tasklist names, depth 1) ----
named = set()
for tok in re.findall(r"`([^`\s]+)`", plan_text):
    t = tok.strip(".,;:")
    if "/" in t and re.search(r"\.[A-Za-z]{1,5}$", t) and (repo / t).is_file():
        named.add(t)
tree_paths = {str(spec.relative_to(repo)), str(plan.relative_to(repo))} | named
out_root = out.resolve()
files = []
for rel in sorted(tree_paths):
    p = (repo / rel).resolve()
    if out_root in p.parents:
        continue
    files.append({"path": rel, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
canon = json.dumps([[f["path"], f["sha256"]] for f in files], separators=(",", ":"))
tree_sha = hashlib.sha256(canon.encode()).hexdigest()
snap = ["input_tree_sha256: " + tree_sha, "file_list:"]
for f in files:
    snap += ["  - path: " + f["path"], "    sha256: " + f["sha256"]]
snap.append("file_count: %d" % len(files))
(out / "artifacts" / "input-snapshot.yaml").write_text("\n".join(snap) + "\n")

# ---- Step 1B.0 Pass 1: labelled ids outside fences ----
ID = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
parsed, fence = [], False
for n, line in enumerate(spec_lines, 1):
    if line.strip().startswith("```"):
        fence = not fence
        continue
    if fence:
        continue
    for m in ID.findall(line):
        if m not in [p[0] for p in parsed]:
            parsed.append((m, n))
parsed_spans = {n for _, n in parsed}  # list item owns its own line here (no continuations)

# ---- Pass 2: requirement-shaped lines Pass 1 missed (quote-pinned) ----
STOP = set("a an the and or but of to in on at by for with from as is are was were be been being it its this that these those which who not no nor than then so if each every any all both per via into onto over under".split())
inf_lines = [11, 13, 15, 17, 28, 29, 30, 31, 32]
inferred = []
for k, n in enumerate(inf_lines, 1):
    if n in parsed_spans:
        continue
    text = spec_lines[n - 1].lstrip("- ").strip()
    sents = re.split(r"(?<=\.)\s+", text)
    quote = " ".join(sents[:2])
    assert quote in spec_lines[n - 1], (n, quote)
    inferred.append(("INF-%03d" % k, n, quote))


def words(s):
    return [w for w in re.findall(r"[a-z0-9_\-]+", s.casefold()) if w not in STOP and len(w) > 1]


# ---- tasklist items ----
tasks = {}
for m in re.finditer(r"^## Task (\d+):.*?(?=^## |\Z)", plan_text, re.S | re.M):
    tasks["Task %s" % m.group(1)] = m.group(0)

matrix = []
for rid, n in parsed:
    hit = [t for t, body in tasks.items() if re.search(r"\b%s\b" % re.escape(rid), body)]
    matrix.append(dict(id=rid, source="parsed", line=n, tasks=hit, method="exact" if hit else "none"))
for rid, n, quote in inferred:
    qw = set(words(quote))
    best, ratio = None, 0.0
    for t, body in tasks.items():
        r = len(qw & set(words(body))) / len(qw) if qw else 0.0
        if r > ratio:
            best, ratio = t, r
    ok = ratio >= 0.6
    matrix.append(dict(id=rid, source="inferred", line=n, quote=quote, tasks=[best] if ok else [],
                       method="containment" if ok else "none", ratio=round(ratio, 3)))

p_rows = [r for r in matrix if r["source"] == "parsed"]
i_rows = [r for r in matrix if r["source"] == "inferred"]
cov = sum(1 for r in p_rows if r["tasks"]) / len(p_rows) if p_rows else None
cov_u = sum(1 for r in matrix if r["tasks"]) / len(matrix) if matrix else None
unm = [r["id"] for r in p_rows if not r["tasks"]]
unm_u = [r["id"] for r in matrix if not r["tasks"]]
density = len(unm_u) / len(matrix) if matrix else None
res = dict(tree_sha=tree_sha, file_count=len(files), parsed=len(p_rows), inferred=len(i_rows),
           coverage_pct=cov, coverage_pct_union=round(cov_u, 4) if cov_u is not None else None,
           unmapped=unm, unmapped_union=unm_u, s_dev_density=density,
           coverage_degraded="parsed-sparse" if len(i_rows) > len(p_rows) else None, tasks=len(tasks))
md = ["# Coverage matrix (UC-1)", "", "| id | source | spec line | match | tasks | ratio |", "|---|---|---|---|---|---|"]
for r in matrix:
    md.append("| %s | %s | %d | %s | %s | %s |" % (r["id"], r["source"], r["line"], r["method"], ", ".join(r["tasks"]) or "-", r.get("ratio", "-")))
md += ["", "## Inferred requirements (Pass 2)", "", "| id | quote | citation | match |", "|---|---|---|---|"]
for r in i_rows:
    md.append("| %s | %s | source.md:%d | %s %s |" % (r["id"], r["quote"].replace("|", "/"), r["line"], r["method"], ", ".join(r["tasks"])))
md += ["", "```json", json.dumps(res, indent=1), "```"]
(out / "artifacts" / "coverage-matrix.md").write_text("\n".join(md) + "\n")
print(json.dumps(res, indent=1))
print("files:", *[f["path"] for f in files], sep="\n  ")
