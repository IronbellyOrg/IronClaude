"""T2 analysis: what differs between consecutive collections, and is each difference a real change or noise?"""

from __future__ import annotations

import json
import sys
from pathlib import Path

D = Path(sys.argv[1])


def flat(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items():
            yield from flat(v, f"{p}/{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from flat(v, f"{p}[{i}]")
    else:
        yield p, o


def load(n):
    return json.loads((D / f"t2-{n}.facts.json").read_text()), json.loads((D / f"t2-{n}.raw.json").read_text())


for a, b in ((1, 2), (2, 3), (1, 3)):
    (fa, ra), (fb, rb) = load(a), load(b)
    wa, wb = fa["wake"], fb["wake"]
    added = sorted(set(wb["rows"]) - set(wa["rows"]))
    removed = sorted(set(wa["rows"]) - set(wb["rows"]))
    changed = sorted(k for k in set(wa["rows"]) & set(wb["rows"]) if wa["rows"][k] != wb["rows"][k])
    other = {k: (wa[k] != wb[k]) for k in ("orca_available", "sources", "frozen", "bound_reached", "lower_bound")}
    # which raw JSON v1 leaf paths differ at all (anonymize row ids so lists compare by position of the same id)
    ra_rows = {r["row_id"]: r for r in ra["rows"]}
    rb_rows = {r["row_id"]: r for r in rb["rows"]}
    raw_diff = {}
    for rid in set(ra_rows) & set(rb_rows):
        for (p, va), (_, vb) in zip(flat(ra_rows[rid]), flat(rb_rows[rid])):
            if va != vb:
                key = p.split("/", 1)[-1] if "/" in p else p
                key = key.split("[")[0]
                raw_diff[key] = raw_diff.get(key, 0) + 1
    print(json.dumps({
        "pair": f"t2-{a} vs t2-{b}",
        "orca_rows_added": added, "orca_rows_removed": removed, "orca_rows_changed": changed,
        "other_wake_fields_changed": {k: v for k, v in other.items() if v},
        "raw_row_fields_that_differ_for_rows_present_in_both": raw_diff,
        "observed_at": (ra["observed_at"], rb["observed_at"]),
        "sources_added": sorted(set(map(tuple, wb["sources"])) - set(map(tuple, wa["sources"])))[:6],
    }, default=str))
