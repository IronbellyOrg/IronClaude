"""T2 follow-up: for rows present in two collections whose included fields differ, was the source unscanned (budget cut)?"""

from __future__ import annotations

import json
import sys
from pathlib import Path

D = Path(sys.argv[1])
FIELDS = ("class", "waiting_kind", "rule", "policy", "person_started")


def load(n):
    return json.loads((D / f"t2-{n}.raw.json").read_text())


def cut(raw):
    return {s["name"].split()[-1] for s in raw["sources"] if s["unscanned"] and "worker-show" in s["name"]}


for a, b in ((1, 2), (2, 3)):
    ra, rb = load(a), load(b)
    rows_a = {r["row_id"]: r for r in ra["rows"]}
    rows_b = {r["row_id"]: r for r in rb["rows"]}
    ca, cb = cut(ra), cut(rb)
    diffs = []
    for rid in sorted(set(rows_a) & set(rows_b)):
        if not rid.startswith("orca:"):
            continue
        x, y = rows_a[rid], rows_b[rid]
        ch = {f: (x[f], y[f]) for f in FIELDS if x[f] != y[f]}
        sx = {k: (x["safe_to_close"][k], y["safe_to_close"][k]) for k in ("terminal", "worktree") if x["safe_to_close"][k] != y["safe_to_close"][k]}
        if ch or sx:
            dispatch = rid.split(":", 1)[1]
            diffs.append({"row": rid, "changed": ch, "safe_changed": sx,
                          "source_unscanned_in_first": dispatch in ca, "source_unscanned_in_second": dispatch in cb})
    print(json.dumps({"pair": f"t2-{a} vs t2-{b}", "worker_show_calls_unscanned": [len(ca), len(cb)],
                      "summary_bound_reached": [ra["summary"]["bound_reached"], rb["summary"]["bound_reached"]],
                      "orca_rows_with_included_field_changes": len(diffs),
                      "of_which_source_was_cut_in_either": sum(1 for d in diffs if d["source_unscanned_in_first"] or d["source_unscanned_in_second"]),
                      "examples": diffs[:4]}))
