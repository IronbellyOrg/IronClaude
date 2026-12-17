"""S3: why are almost all rows 'could not determine'? Try other --root values (read-only; nothing is published)."""

from __future__ import annotations

import json
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.sweep import classify, commands, probes, report
from superclaude.cli.sweep.models import SweepContext

RUN = "run_3c5063203944"


def one(root_arg: str) -> dict:
    t0 = time.time()
    try:
        root = commands._check_root(root_arg)
    except Exception as exc:  # recorded
        return {"root": root_arg, "root_check": f"{type(exc).__name__}: {str(exc)[:120]}"}
    now = datetime.now(timezone.utc).replace(microsecond=0)
    span = commands._parse_window("6h")
    ctx = SweepContext(now, span, now - span, root, (RUN,))
    budget = probes.Budget(shows=120, total_s=240)
    result = classify.classify_all(probes.collect(ctx, (RUN,), root, budget), ctx)
    raw = report.to_json(result, ctx, "")
    unscanned = Counter(s["unscanned"] for s in raw["sources"] if s["unscanned"])
    orca = [r for r in raw["rows"] if r["row_id"].startswith("orca:")]
    return {"root": str(root), "seconds": round(time.time() - t0, 1), "orca_rows": len(orca),
            "orca_classes": dict(Counter(r["class"] for r in orca)), "unscanned_reasons": dict(unscanned),
            "worktrees": len(raw["worktrees"])}


if __name__ == "__main__":
    print(json.dumps(one(sys.argv[1])))
