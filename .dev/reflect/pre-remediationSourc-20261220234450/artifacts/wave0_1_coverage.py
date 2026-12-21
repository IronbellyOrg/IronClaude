"""Wave 0.4 input snapshot + Wave 1B UC-1 coverage matcher (pure string arithmetic, no LLM).

Run: uv run python <this file>. Reads only; writes input-snapshot.yaml and coverage-matrix.yaml
under the reflect output directory.
"""
import hashlib
import json
import pathlib
import re

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
OUT = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450"
PKG = ROOT / ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135"
SPEC = PKG / "source.md"
TASK = PKG / "TASK-WF-remediationSourc-20261220-234135.md"

spec_text = SPEC.read_text()
task_text = TASK.read_text()
spec_lines = spec_text.splitlines()

# ---- Wave 0.4: input tree snapshot (tasklist, spec, referenced existing files, depth 1) ----
EXCLUDES = ("__pycache__", ".pyc", ".pytest_cache", ".mypy_cache", ".ruff_cache")
path_re = re.compile(r"(?<![\w/.\-])((?:\.dev|src|tests|docs)/[\w./\-]+?\.(?:py|md|txt|sh|yaml|yml))")
refs = set()
for m in path_re.finditer(task_text):
    p = ROOT / m.group(1)
    if p.is_file() and not any(x in str(p) for x in EXCLUDES):
        refs.add(p)
files = sorted({TASK, SPEC} | refs)
out_root = OUT.resolve()
entries = []
for p in files:
    rp = p.resolve()
    if out_root == rp or out_root in rp.parents:
        continue
    entries.append((str(p.relative_to(ROOT)), hashlib.sha256(p.read_bytes()).hexdigest()))
entries.sort()
tree = hashlib.sha256(json.dumps(entries, separators=(",", ":")).encode()).hexdigest()
snap = ["input_tree_sha256: " + tree, "file_list:"]
for rel, sha in entries:
    snap += [f"  - path: {rel}", f"    sha256: {sha}"]
snap.append(f"file_count: {len(entries)}")
(OUT / "artifacts/input-snapshot.yaml").write_text("\n".join(snap) + "\n")
tasklist_sha = dict(entries)[str(TASK.relative_to(ROOT))]
spec_sha = dict(entries)[str(SPEC.relative_to(ROOT))]

# ---- Wave 1B.0 Pass 1: ID_REGEX (fenced code skipped) ----
ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
in_fence = False
parsed = []
for i, line in enumerate(spec_lines, 1):
    if line.strip().startswith("```"):
        in_fence = not in_fence
        continue
    if in_fence:
        continue
    for m in ID_REGEX.finditer(line):
        parsed.append((m.group(1), i, line.lstrip("- ").strip()))

# ---- Wave 1B.0 Pass 2: quote-pinned inferred rows (line numbers into source.md) ----
# acceptance bullets without a parsed ID, Files bullets (enumerated deliverables), hardening blockers
inf_lines = list(range(28, 34)) + list(range(11, 23)) + [54, 55, 56]
parsed_span_lines = {ln for _, ln, _ in parsed}
inferred = []
for n, ln in enumerate(inf_lines, 1):
    if ln in parsed_span_lines:
        continue  # parsed wins on overlap
    quote = spec_lines[ln - 1].lstrip("- ").strip()
    inferred.append((f"INF-{n:03d}", ln, quote))

# ---- tasklist items ----
items = {}
cur = None
for line in task_text.splitlines():
    m = re.match(r"## Task (\d+):", line)
    if m:
        cur = f"Task {m.group(1)}"
        items[cur] = []
    elif line.startswith("## "):
        cur = None
    if cur:
        items[cur].append(line)
items = {k: "\n".join(v) for k, v in items.items()}

STOP = set("""a an the and or but nor of in on at to for from by with without as is are was were be been being
has have had do does did not no that this these those it its into onto than then so such also only any
each every both either all per via when where which who whom whose will would shall should can could may
might must if else up out over under after before between""".split())


def cw(text):
    return {w for w in re.findall(r"[a-z0-9_]+", text.casefold()) if w not in STOP and len(w) > 1}


rows = []
for rid, ln, q in parsed:
    hit = [k for k, v in items.items() if re.search(r"\b" + re.escape(rid) + r"\b", v)]
    rows.append({"id": rid, "source": "parsed", "line": ln, "matched": hit, "method": "exact" if hit else "none", "ratio": None})
for rid, ln, q in inferred:
    words = cw(q)
    best = (0.0, None)
    for k, v in items.items():
        r = len(words & cw(v)) / len(words) if words else 0.0
        if r > best[0]:
            best = (r, k)
    ok = best[0] >= 0.6
    rows.append({"id": rid, "source": "inferred", "line": ln, "matched": [best[1]] if ok else [], "method": "containment" if ok else "none", "ratio": round(best[0], 4), "best": best[1]})

pr = [r for r in rows if r["source"] == "parsed"]
ir = [r for r in rows if r["source"] == "inferred"]
pm = sum(1 for r in pr if r["method"] != "none")
um = sum(1 for r in rows if r["method"] != "none")
cov = round(pm / len(pr), 4) if pr else None
covu = round(um / len(rows), 4) if rows else None
unm_p = [r["id"] for r in pr if r["method"] == "none"]
unm_u = [r["id"] for r in rows if r["method"] == "none"]
sdev = round(len(unm_u) / len(rows), 4) if rows else None

lines = [
    f"input_tree_sha256: {tree}",
    f"tasklist_sha256: {tasklist_sha}",
    f"spec_sha256: {spec_sha}",
    f"parsed_count: {len(pr)}",
    f"inferred_count: {len(ir)}",
    f"coverage_pct: {cov}",
    f"coverage_pct_union: {covu}",
    f"coverage_degraded: {'parsed-sparse' if len(ir) > len(pr) else 'null'}",
    f"unmapped_requirements: {unm_p}",
    f"unmapped_requirements_union: {unm_u}",
    f"S_dev_density: {sdev}",
    "matrix:",
]
for r in rows:
    lines.append(f"  - id: {r['id']}  source: {r['source']}  spec_line: {r['line']}  method: {r['method']}  matched: {r['matched']}  best_ratio: {r['ratio']}  best_task: {r.get('best')}")
lines.append("inferred_rows:")
for rid, ln, q in inferred:
    lines.append(f"  - id: {rid}\n    citation: source.md:{ln}\n    quote: {json.dumps(q)}")
(OUT / "artifacts/coverage-matrix.yaml").write_text("\n".join(lines) + "\n")
print("\n".join(lines[:12]))
for r in rows:
    print(r["id"], r["source"], "L%d" % r["line"], r["method"], r["ratio"], r.get("best"))
print("snapshot files:", len(entries))
