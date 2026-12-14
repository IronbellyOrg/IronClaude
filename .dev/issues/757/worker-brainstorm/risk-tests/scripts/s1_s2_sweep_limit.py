"""S1/S2: how far can one sweep go? Read-only. S1 = collection time and coverage for several show caps.
S2 = does running the worker-show reads in parallel give the same answers, faster, without errors?"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from superclaude.cli.sweep import classify, commands, probes, report  # noqa: E402
from superclaude.cli.sweep.models import SweepContext  # noqa: E402

RUN = "run_3c5063203944"
ROOT = Path("/home/coder/workspaces/worktrees/IronClaude/Coordinator")
SHIM = "/home/coder/.config/orca/linux-orca-cli-shim/orca"


def s1(shows: int, total_s: float) -> dict:
    t0 = time.time()
    now = datetime.now(timezone.utc).replace(microsecond=0)
    span = commands._parse_window("6h")
    ctx = SweepContext(now, span, now - span, ROOT, (RUN,))
    budget = probes.Budget(shows=shows, total_s=total_s)
    collected = probes.collect(ctx, (RUN,), ROOT, budget)
    result = classify.classify_all(collected, ctx)
    raw = report.to_json(result, ctx, "")
    cut = sum(1 for s in raw["sources"] if s["unscanned"] and "worker-show" in s["name"])
    shown = sum(1 for s in raw["sources"] if "worker-show" in s["name"] and not s["unscanned"])
    other_unscanned = [s["name"][:40] for s in raw["sources"] if s["unscanned"] and "worker-show" not in s["name"]]
    classes = raw["summary"]["counts"]
    orca_rows = [r for r in raw["rows"] if r["row_id"].startswith("orca:")]
    return {"shows_cap": shows, "total_s_cap": total_s, "seconds": round(time.time() - t0, 1), "orca_calls": budget.orca_calls,
            "worker_show_read": shown, "worker_show_unscanned": cut, "other_unscanned": other_unscanned,
            "bound_reached": raw["summary"]["bound_reached"], "orca_rows": len(orca_rows),
            "orca_rows_could_not_determine": sum(1 for r in orca_rows if r["class"] == "could not determine"),
            "class_counts": {k: v for k, v in classes.items() if v}}


def dispatch_ids(n: int) -> list[str]:
    p = subprocess.run([SHIM, "orchestration", "worker-list", "--run", RUN, "--json"], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    ws = json.loads(p.stdout)["result"]["workers"]
    seen = []
    for w in ws:
        d = w.get("dispatchId")
        if isinstance(d, str) and d not in seen:
            seen.append(d)
    return seen[:n]


def show(d: str) -> tuple[int, str]:
    p = subprocess.run([SHIM, "orchestration", "worker-show", "--dispatch", d, "--json"], capture_output=True, text=True,
                       stdin=subprocess.DEVNULL, timeout=30)
    try:
        j = json.loads(p.stdout)
        # drop per-call request ids; keep the substance
        j.pop("id", None)
        j.pop("_meta", None)
        body = json.dumps(j, sort_keys=True)
    except ValueError:
        body = "UNPARSED"
    return p.returncode, hashlib.sha256(body.encode()).hexdigest()[:12]


def s2(ids: list[str], workers: int) -> dict:
    t0 = time.time()
    if workers == 1:
        res = [show(d) for d in ids]
    else:
        with ThreadPoolExecutor(max_workers=workers) as ex:
            res = list(ex.map(show, ids))
    secs = round(time.time() - t0, 1)
    fail = sum(1 for rc, h in res if rc != 0 or h == "UNPARSED")
    combined = hashlib.sha256("".join(h for _, h in res).encode()).hexdigest()[:12]
    return {"threads": workers, "calls": len(ids), "seconds": secs, "per_call_s": round(secs / len(ids), 3), "failed": fail, "answers_digest": combined}


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "s1":
        print(json.dumps(s1(int(sys.argv[2]), float(sys.argv[3]))))
    else:
        ids = dispatch_ids(int(sys.argv[2]))
        print(json.dumps(s2(ids, int(sys.argv[3]))))
