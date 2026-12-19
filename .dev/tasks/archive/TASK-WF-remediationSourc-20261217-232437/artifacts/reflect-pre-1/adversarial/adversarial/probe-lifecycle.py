"""Read-only probe for the adversarial debate (producer pin, spec line 30).

Uses only the helpers of tests/sweep/test_classify.py and the production to_json; writes nothing.
"""
import sys

sys.path.insert(0, "/home/coder/workspaces/worktrees/IronClaude/issue-1443")

from datetime import datetime, timezone

from superclaude.cli.sweep import report as report_module
from tests.sweep.test_classify import make_ctx, orca, run, sweep_input

now = datetime(2026, 11, 8, 12, 0, tzinfo=timezone.utc)
ctx = make_ctx(now)
for outcome in ("succeeded", "partial", "failed", None, "in_progress"):
    res = run(sweep_input(now, orca_rows=[orca(outcome=outcome)]), ctx)
    data = report_module.to_json(res, ctx, "")
    print(
        outcome,
        [(r["row_id"], r["detail"]["dimensions"]["lifecycle"]) for r in data["rows"]],
    )
