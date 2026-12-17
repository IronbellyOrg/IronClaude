"""Deterministic prep for reflect UC-1 (Wave 0 step 0.4 and Wave 1B.0/1B matching). Stdlib only, no LLM."""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
OUT = Path(sys.argv[1])
PKG = Path(sys.argv[2])
TASKLIST = PKG / (PKG.name + ".md")
SPEC = PKG / "source.md"

# ---- step 0.4: input tree (tasklist, spec, existing repo files the tasklist names in backticks; depth 1)
body = TASKLIST.read_text(encoding="utf-8")
linked = sorted(
    {m for m in re.findall(r"`([A-Za-z0-9_./-]+\.(?:py|md|json|txt|yml|yaml))`", body) if (ROOT / m).is_file()}
)
tree = [str(TASKLIST), str(SPEC)] + linked
file_list = sorted((p, hashlib.sha256((ROOT / p).read_bytes()).hexdigest()) for p in tree)
tree_sha = hashlib.sha256(json.dumps(file_list, separators=(",", ":")).encode()).hexdigest()
lines = [f"input_tree_sha256: {tree_sha}", "file_list:"]
for p, h in file_list:
    lines += [f"  - path: {p}", f"    sha256: {h}"]
lines.append(f"file_count: {len(file_list)}")
(OUT / "artifacts" / "input-snapshot.yaml").write_text("\n".join(lines) + "\n", encoding="utf-8")

# ---- step 1B.0 Pass 1: ID_REGEX over the spec, fenced code skipped
spec_text = SPEC.read_text(encoding="utf-8")
spec_lines = spec_text.split("\n")
no_fence = re.sub(r"```.*?```", "", spec_text, flags=re.S)
parsed_ids = sorted(set(re.findall(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b", no_fence)))

# ---- Pass 2: quote-pinned rows; a row whose quote is not inside its cited line is dropped
rows = json.loads((OUT / "artifacts" / "inf-rows.json").read_text(encoding="utf-8"))
valid, dropped = [], []
for r in rows:
    line = spec_lines[r["line"] - 1] if 0 < r["line"] <= len(spec_lines) else ""
    (valid if r["quote"] in line else dropped).append(r)

# ---- tasklist items
blocks = re.split(r"(?m)^## Task (\d+): ", body)
tasks = {}
for i in range(1, len(blocks), 2):
    tasks[int(blocks[i])] = blocks[i + 1]

STOP = set(
    "a an the and or but nor of in on at to for from by with as is are was were be been being "
    "it its this that these those which who whom whose will would shall should can could may might must "
    "do does did has have had not no than then so if when where while each every any all into onto per".split()
)


def words(text):
    return [w for w in re.findall(r"[a-z0-9_]+", text.casefold()) if w not in STOP]


matrix = []
for r in valid:
    qw = words(r["quote"])
    best_n, best_ratio = None, 0.0
    for n in sorted(tasks):
        tw = set(words(tasks[n]))
        ratio = sum(1 for w in qw if w in tw) / len(qw) if qw else 0.0
        if ratio > best_ratio:
            best_n, best_ratio = n, ratio
    hit = best_ratio >= 0.6
    matrix.append(
        {
            "requirement_id": r["id"],
            "source": "inferred",
            "citation": f"source.md:{r['line']}",
            "matched_task_ids": [f"Task {best_n}"] if hit else [],
            "match_method": "containment" if hit else "none",
            "ratio": round(best_ratio, 4),
        }
    )

matched = sum(1 for m in matrix if m["match_method"] != "none")
total = len(matrix)
unmatched = [m["requirement_id"] for m in matrix if m["match_method"] == "none"]
result = {
    "parsed_ids": parsed_ids,
    "parsed_count": len(parsed_ids),
    "inferred_valid": total,
    "inferred_dropped_at_emission": [r["id"] for r in dropped],
    "coverage_pct": None if not parsed_ids else 0.0,
    "coverage_pct_union": round(matched / total, 4) if total else None,
    "unmapped_requirements_union": unmatched,
    "S_scope": len(tasks),
    "S_dev_density": round(len(unmatched) / total, 4) if total else None,
    "coverage_degraded": "parsed-sparse" if total > len(parsed_ids) else None,
    "matrix": matrix,
    "input_tree_sha256": tree_sha,
    "input_tree_file_count": len(file_list),
}
(OUT / "artifacts" / "coverage-matrix.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in result.items() if k != "matrix"}, indent=2))
for m in matrix:
    print(m["requirement_id"], m["match_method"], m["matched_task_ids"], m["ratio"])
