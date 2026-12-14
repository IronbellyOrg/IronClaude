"""Merge the first run's 135 inferred rows (spec lines <= 232 are unchanged) with the addendum rows (lines 233-255)."""
import json
import sys
from pathlib import Path

old, out = Path(sys.argv[1]), Path(sys.argv[2])
rows = json.loads(old.read_text())
new = [
    [236, "Where a note below adds detail the design does not state", "(call that confirmation OQ-6 in the plan)."],
    [240, "New plan: the route line is written only for `--route medium`", "before the code changes."],
    [241, "New plan: every test that asserts new wording lives in, or is run only after,", "an earlier task cannot reach."],
    [242, "New plan: the task that edits `src/superclaude/agents/workflow-reviser.md` also copies the plugin twin in the same task.", None],
    [244, "New plan: a `## Risks` section before the first phase states the four risks", "plus the agent body-hash pins of F7."],
    [245, "New plan: the closing task writes `./artifacts/pr-notes.md` in the package", "The executor files no issue and posts nothing."],
    [246, "New plan: those pins are named, the four hashes are recomputed with the test's own rule", "must not be refreshed without that yes."],
    [247, "New plan (no change to the printed JSON shape): the order of k is defined and documented", "nearest first;"],
    [251, "The new plan opens with a phase that writes every new or rewritten test and records that it fails on the unchanged code", "before any production change."],
    [252, "goes into the acceptance bullets of the last task", "no verification-only task."],
    [252, "The failure-injection tests include the all-ids-rejected case (`release`, no placement, no final review).", None],
    [253, "The protocol-text task rewrites both lines and the prose-pin task updates that pin.", None],
    [253, "The `mark once` step of the surgical route in `refs/remediation.md` section 2 must agree with the Medium route", "follows the final review."],
    [254, "so the reconcile rule is stated as: a report with no stated count is not a gap", "does not add to `unreadable`."],
    [255, "Task text says how a `ValueError` from `route()` becomes an `E-REMEDIATE-*` exit 1", None],
    [255, "the contract-free `route` example uses `--fix-cycles 0`", None],
    [255, "every task has a `Covers:` line or a stated reason it has none.", None],
]
out.write_text(json.dumps(rows + new))
print(len(rows), "+", len(new), "=", len(rows + new))
