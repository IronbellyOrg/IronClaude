"""Extract the quoted citations of the merged register and the inferred rows of the coverage matrix, then check each quote against its file lines.

Usage: extract_citations.py <run-dir> <repo-root>
Writes artifacts/citations-to-validate.json (finding citations) and artifacts/inferred-citations.json (inferred rows),
and artifacts/quote-check.json (deterministic substring check of every citation against the cited lines).
"""
import json
import re
import sys
from pathlib import Path

RUN = Path(sys.argv[1])
ROOT = Path(sys.argv[2])
text = (RUN / "adversarial/merged-output.md").read_text()

cites = []
cur = None
for line in text.splitlines():
    m = re.match(r"^### (M-\d+) ", line)
    if m:
        cur = m.group(1)
        n = 0
        continue
    if line.startswith("## "):
        cur = None
    if cur is None:
        continue
    b = re.match(r"^- `([^`]+?):(\d+)(?:-(\d+))?` (.*)$", line)
    if not b:
        continue
    rest = b.group(4).strip()
    if rest.startswith('"'):
        q = rest[1 : rest.rfind('"')]
    elif rest.startswith("`"):
        q = rest[1 : rest.find("`", 1)]
    else:
        q = rest
    n += 1
    cites.append({"id": f"{cur}.c{n}", "path": b.group(1), "line_start": int(b.group(2)), "line_end": int(b.group(3) or b.group(2)), "quote": q})

cm = json.loads((RUN / "artifacts/coverage-matrix.json").read_text())
SRC = ".dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658/source.md"
inf = [{"id": r["id"], "path": SRC, "line_start": r["line"], "line_end": r["line"], "quote": r["quote"]} for r in cm["rows"] if r["source"] == "inferred"]

(RUN / "artifacts/citations-to-validate.json").write_text(json.dumps(cites, indent=1) + "\n")
(RUN / "artifacts/inferred-citations.json").write_text(json.dumps(inf, indent=1) + "\n")


def norm(s):
    s = s.replace("`", "").replace("\\|", "|").replace('\\"', '"')
    return re.sub(r"\s+", " ", s).strip().lower()


results = []
for c in cites + inf:
    p = ROOT / c["path"]
    if not p.is_file():
        results.append({**c, "result": "missing-file"})
        continue
    lines = p.read_text(errors="replace").splitlines()
    lo, hi = max(1, c["line_start"] - 0), min(len(lines), c["line_end"] + 0)
    seg = norm(" ".join(lines[lo - 1 : hi]))
    q = norm(c["quote"])
    # a quote may carry "..." gaps or end with an ellipsis; check each piece
    pieces = [x.strip() for x in re.split(r"\.\.\.|…", q) if x.strip()]
    ok = bool(pieces) and all(x in seg for x in pieces)
    results.append({**c, "result": "held" if ok else "no-match"})
(RUN / "artifacts/quote-check.json").write_text(json.dumps(results, indent=1) + "\n")
held = sum(r["result"] == "held" for r in results)
print("finding citations", len(cites), "inferred rows", len(inf), "held", held, "of", len(results))
for r in results:
    if r["result"] != "held":
        print(r["result"], r["id"], r["path"], r["line_start"], r["line_end"], r["quote"][:90])
