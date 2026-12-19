"""Test scaffolding for issue #757 (not product code): one read-only watchman-style collection.

Runs the sweep's own collect + classify + to_json in memory (no report is published), then prints
one JSON summary line and writes the raw JSON and the proposed fingerprint inputs to --out.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.sweep import classify, commands, probes, report
from superclaude.cli.sweep.models import SweepContext


def health(src) -> str:
    if src.unscanned:
        return "unscanned"
    return src.coverage if src.coverage in ("unknown", "unscanned") else "read"


def wake_facts(result) -> dict:
    """The facts that may wake the coordinator (design: orca rows, contracts, source health, frozen)."""
    rows = {}
    for r in result.rows:
        if not r.row.row_id.startswith("orca:"):
            continue  # transcript (person session) churn is quiet
        c = r.row.contract
        rows[r.row.row_id] = {
            "class": r.classification.class_name,
            "kind": r.classification.waiting_kind,
            "rule": r.classification.rule,
            "policy": r.policy,
            "safe": [r.safe.terminal, r.safe.worktree],
            "contract": None
            if c is None
            else [str(c.path), c.worker_status, c.blocked_question, c.reason, str(c.report_path), c.command],
        }
    return {
        "orca_available": result.orca_available,
        "sources": sorted((s.name, health(s)) for s in result.sources),
        "rows": rows,
        "frozen": sorted(w.path for w in result.worktrees if w.frozen),
        "bound_reached": result.summary["bound_reached"],
        "lower_bound": result.summary["total_is_lower_bound"],
    }


def all_facts(result) -> dict:
    """Everything the design calls 'included or quiet', so a diff shows which quiet field moves."""
    facts = wake_facts(result)
    facts["transcript_rows"] = {
        r.row.row_id: [r.classification.class_name, r.classification.rule]
        for r in result.rows
        if not r.row.row_id.startswith("orca:")
    }
    facts["worktrees"] = {
        w.path: [w.status_read, w.removable, [(p.id, p.location, p.state) for p in w.packages]]
        for w in result.worktrees
    }
    return facts


def digest(obj) -> str:
    return hashlib.sha256(json.dumps(obj, sort_keys=True, default=str).encode()).hexdigest()[:16]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--label", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    summary = {"label": a.label, "ok": False}
    try:
        now = datetime.now(timezone.utc).replace(microsecond=0)
        span = commands._parse_window("6h")
        root = Path(a.root).resolve()
        ctx = SweepContext(now, span, now - span, root, (a.run,))
        budget = probes.Budget()
        collected = probes.collect(ctx, (a.run,), root, budget)
        result = classify.classify_all(collected, ctx)
        raw = report.to_json(result, ctx, "")
        (out / f"{a.label}.raw.json").write_text(json.dumps(raw, indent=1, default=str))
        wf, af = wake_facts(result), all_facts(result)
        (out / f"{a.label}.facts.json").write_text(json.dumps({"wake": wf, "all": af}, indent=1, default=str))
        summary.update(
            ok=True,
            seconds=round(time.time() - t0, 2),
            orca_calls=budget.orca_calls,
            orca_available=result.orca_available,
            orca_binary=collected.orca_binary,
            rows=len(result.rows),
            orca_rows=sum(1 for r in result.rows if r.row.row_id.startswith("orca:")),
            worktrees=len(result.worktrees),
            sources=[(s.name, s.coverage[:40], s.unscanned) for s in result.sources],
            wake_digest=digest(wf),
            all_digest=digest(af),
        )
    except Exception as exc:  # recorded, never hidden
        summary.update(seconds=round(time.time() - t0, 2), error=f"{type(exc).__name__}: {exc}"[:300])
    print(json.dumps(summary, default=str))
    return 0 if summary["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
