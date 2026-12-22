"""Wave 5: render the Inferred requirements (Pass 2) table into REPORT.md (no model call).

Usage (repository root): uv run python -I render_inferred.py [dropped-id ...]
Rows named on the command line were dropped by the evidence validator and go to the postscript.
"""
import json
import pathlib
import sys

OUT = pathlib.Path(".dev/tasks/to-do/TASK-WF-designSpecR2-20261222-145506/artifacts/reflect-pre")
dropped = set(sys.argv[1:])
rows = json.loads((OUT / "artifacts/coverage-matrix.json").read_text(encoding="utf-8"))["rows"]
inf = [r for r in rows if r["source"] == "inferred"]
lines = [
    "## Inferred requirements (Pass 2)",
    "",
    "| INF id | Verbatim quote | Citation (file:line) | Match result |",
    "|---|---|---|---|",
]
for r in inf:
    if r["requirement_id"] in dropped:
        continue
    q = r["quote"].replace("|", "\\|")
    res = ", ".join(r["matched_task_ids"]) if r["matched_task_ids"] else "none (ratio %.2f)" % r["ratio"]
    lines.append(f"| {r['requirement_id']} | {q} | {r['citation']} | {res} |")
lines.append("")
if dropped:
    lines.append("Postscript: dropped by the evidence validator (quote did not match the cited lines): " + ", ".join(sorted(dropped)) + ".")
else:
    lines.append("Postscript: no inferred row was dropped.")
report = OUT / "REPORT.md"
text = report.read_text(encoding="utf-8")
marker = "<!--INFERRED_TABLE-->"
if marker in text:
    text = text.replace(marker, "\n".join(lines) + "\n")
else:
    start = text.index("## Inferred requirements (Pass 2)")
    text = text[:start] + "\n".join(lines) + "\n"
report.write_text(text, encoding="utf-8")
print(len(inf) - len(dropped), "rows rendered;", len(dropped), "dropped")
