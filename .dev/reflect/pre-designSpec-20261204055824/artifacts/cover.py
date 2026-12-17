"""Deterministic UC-1 coverage mapping (refs/coverage-mapping.md): ID_REGEX Pass 1, quote check for Pass 2, containment match."""
import json
import re
import sys
from pathlib import Path

spec_path, plan_path, quotes_path, out_path = map(Path, sys.argv[1:5])
spec = spec_path.read_text(encoding="utf-8")
plan = plan_path.read_text(encoding="utf-8")

ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")


def strip_fences(text: str) -> str:
    out, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        out.append("" if fenced else line)
    return "\n".join(out)


parsed_spec = sorted(set(ID_REGEX.findall(strip_fences(spec))))
parsed_plan = sorted(set(ID_REGEX.findall(strip_fences(plan))))

STOP = set(
    "a an the and or but nor of in on at to for from by with without into onto over under as is are was were be been being "
    "it its this that these those which who whom what when where not no does do did has have had will would shall should may might can could "
    "than then so if also each any all both only one same other such per via".split()
)


def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9][a-z0-9_\-\.]*", text.casefold()) if w not in STOP]


tasks = []
for m in re.finditer(r"^## Task (\d+):.*?(?=^## |\Z)", plan, flags=re.S | re.M):
    tasks.append((int(m.group(1)), set(words(m.group(0)))))

lines = spec.splitlines()
rows = []
for rid, quote in json.loads(quotes_path.read_text(encoding="utf-8")):
    hits = [i + 1 for i, ln in enumerate(lines) if quote in ln]
    if not hits:
        rows.append({"id": rid, "quote": quote, "valid": False, "line": None, "best_task": None, "ratio": 0.0, "match": "none"})
        continue
    qw = words(quote)
    best_task, best_ratio = None, 0.0
    for tid, tw in tasks:
        ratio = sum(1 for w in qw if w in tw) / len(qw) if qw else 0.0
        if ratio > best_ratio:
            best_task, best_ratio = tid, ratio
    matched = best_ratio >= 0.6
    rows.append(
        {
            "id": rid,
            "quote": quote,
            "valid": True,
            "line": hits[0],
            "content_words": len(qw),
            "best_task": best_task if matched else None,
            "best_task_any": best_task,
            "ratio": round(best_ratio, 4),
            "match": "containment" if matched else "none",
        }
    )

valid = [r for r in rows if r["valid"]]
matched = [r for r in valid if r["match"] == "containment"]
result = {
    "parsed_spec_ids": parsed_spec,
    "parsed_tasklist_ids": parsed_plan,
    "parsed_count": len(parsed_spec),
    "inferred_emitted": len(rows),
    "inferred_valid": len(valid),
    "inferred_invalid": [r["id"] for r in rows if not r["valid"]],
    "matched": len(matched),
    "coverage_pct": None if not parsed_spec else 0.0,
    "coverage_pct_union": round(len(matched) / len(valid), 4) if valid else None,
    "unmapped_requirements_union": [r["id"] for r in valid if r["match"] == "none"],
    "S_dev_density_union": round((len(valid) - len(matched)) / len(valid), 4) if valid else None,
    "rows": rows,
}
out_path.write_text(json.dumps(result, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in result.items() if k != "rows"}, indent=2))
