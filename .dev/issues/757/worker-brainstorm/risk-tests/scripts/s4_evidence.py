"""S4: evidence for the 'could not determine' bug. Read-only; one full collection (all workers read), grouped three ways."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.sweep import classify, commands, probes, report
from superclaude.cli.sweep.models import SweepContext

RUN = "run_3c5063203944"
ROOT = Path("/home/coder/workspaces/worktrees/IronClaude/Coordinator")
OUT = Path(sys.argv[1])

now = datetime.now(timezone.utc).replace(microsecond=0)
span = commands._parse_window("6h")
ctx = SweepContext(now, span, now - span, ROOT, (RUN,))
budget = probes.Budget(shows=150, total_s=240)
inp = probes.collect(ctx, (RUN,), ROOT, budget)
res = classify.classify_all(inp, ctx)
raw = report.to_json(res, ctx, "")
(OUT / "s4.raw.json").write_text(json.dumps(raw, indent=1, default=str))

orca_rows = [r for r in raw["rows"] if r["row_id"].startswith("orca:")]
norm = lambda s: re.sub(r"ctx_[0-9a-f]{12}", "ctx_X", re.sub(r"/home/coder/workspaces/worktrees/[^ ;,)]*", "<path>", s))
by_class = Counter(r["class"] for r in orca_rows)
by_evidence = Counter((r["class"], norm(r["evidence"])[:120]) for r in orca_rows)
notes = Counter(n[:90] for r in orca_rows for n in r["notes"])

# contracts: which dispatches had an unscanned contract source, and where do the candidate paths point?
unscanned_contract = {s["name"].split()[-1]: s["unscanned"] for s in raw["sources"] if s["name"].startswith("contract ") and s["unscanned"]}
worktrees = sorted(w["path"] for w in raw["worktrees"])
where = Counter()
examples = []
for obs in inp.orca_rows:
    if obs.dispatch in unscanned_contract:
        for cand in probes._contract_candidates(obs):
            parent = str(cand.parent)
            inside = any(str(cand).startswith(w.rstrip("/") + "/") for w in worktrees)
            where[(re.sub(r"[0-9a-f]{12}", "X", parent)[:110], inside)] += 1
            if len(examples) < 4:
                examples.append({"dispatch": obs.dispatch, "candidate": str(cand), "status": obs.status, "outcome": obs.outcome,
                                 "liveness": obs.liveness_verdict, "exists": cand.exists()})
terminal = Counter()
for obs in inp.orca_rows:
    terminal[(obs.status, obs.outcome, obs.liveness_verdict)] += 1

summary = {
    "observed_at": raw["observed_at"], "run": RUN, "root": str(ROOT), "worktrees_in_scope": len(worktrees),
    "orca_rows": len(orca_rows), "by_class": dict(by_class),
    "worker_show_unscanned": sum(1 for s in raw["sources"] if "worker-show" in s["name"] and s["unscanned"]),
    "contract_unscanned": len(unscanned_contract), "contract_unscanned_reasons": dict(Counter(unscanned_contract.values())),
    "evidence_groups": [[c, e, n] for (c, e), n in by_evidence.most_common(12)],
    "note_groups": notes.most_common(8),
    "unscanned_contract_candidate_parents": [[p, inside, n] for (p, inside), n in where.most_common(8)],
    "unscanned_contract_examples": examples,
    "orca_status_outcome_liveness": [[list(k), n] for k, n in terminal.most_common(10)],
}
(OUT / "s4-summary.json").write_text(json.dumps(summary, indent=1, default=str))
print(json.dumps(summary, default=str)[:6000])
