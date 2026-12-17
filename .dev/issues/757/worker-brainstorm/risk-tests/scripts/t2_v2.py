"""T2 v2: the fingerprint after the two fixes the first T2 pass pointed to; recomputed offline from the saved facts."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

D = Path(sys.argv[1])


def v2(facts: dict) -> dict:
    w = facts["wake"]
    return {
        "orca_available": w["orca_available"],
        # aggregate sources only; one 'orca worker-show <dispatch>' source per dispatch is dropped
        "sources": sorted(s for s in map(tuple, w["sources"]) if not s[0].startswith("orca worker-show")),
        # safe_to_close.* dropped: it flips to 'could not determine' when the probe budget cuts a worker-show
        "rows": {k: {f: v for f, v in r.items() if f != "safe"} for k, r in w["rows"].items()},
        "frozen": w["frozen"],
    }


def digest(o) -> str:
    return hashlib.sha256(json.dumps(o, sort_keys=True, default=str).encode()).hexdigest()[:16]


labels = ["t1-shim-1", "t1-ide-1", "t1-shim-2", "t1-ide-2", "t1-shim-3", "t1-ide-3", "t2-1", "t2-2", "t2-3"]
res = {}
for lab in labels:
    f = json.loads((D / f"{lab}.facts.json").read_text())
    res[lab] = (digest(v2(f)), len(f["wake"]["rows"]))
print(json.dumps({"v2_digests": {k: v[0] for k, v in res.items()}, "orca_rows": {k: v[1] for k, v in res.items()},
                  "t1_distinct": len({res[k][0] for k in labels[:6]}), "t2_distinct": len({res[k][0] for k in labels[6:]})}))
