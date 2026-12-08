"""Print the matrix rows compactly (read-only helper): uv run python -I show_rows.py coverage-matrix.yaml"""

import re
import sys
from pathlib import Path

rows = re.split(r"\n  - id: ", Path(sys.argv[1]).read_text(encoding="utf-8").split("\nrows:\n", 1)[1].split("\npass2_candidates_dropped:", 1)[0])
for r in rows:
    r = r.lstrip().removeprefix("- id: ")
    g = lambda k: (re.search(rf"^\s*{k}: (.*)$", r, re.M) or [None, ""])[1]
    print(
        r.split("\n", 1)[0],
        "L" + g("spec_line"),
        g("status")[:14],
        g("match_method")[:5],
        g("best_task") or g("matched_task_ids"),
        g("best_ratio"),
        "|",
        g("quote_or_title")[:78],
    )
