"""Append the merged findings to REPORT.md as the final findings-v2 block (the form `remediate.py` reads).
Severity map: blocking -> MAJOR + blocking true; medium -> MAJOR + blocking false; note -> MINOR. Nothing new is claimed:
claims, categories and citations are the merged card's own; `anchor` is an exact plan string for the repairable findings."""
import json
import pathlib
import re

import yaml

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
O = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450"
PLAN_REL = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md"
plan = (ROOT / PLAN_REL).read_text()
mv = yaml.safe_load((O / "adversarial/merged-verdict.yaml").read_text())
ANCHORS = {
    "M1": 'Add one test to tests/pr_submit/test_conflicts_core.py, next to the overlap test',
    "M2": "- tests/pr_submit passes as a whole, and tests/skills/test_post_release_resolve.py still passes",
    "M3": "Goal: Before every remediation push of /sc:pr-submit",
    "M4": 'and ls-remote origin "refs/heads/<HEAD_BRANCH>"',
    "M5": "- make verify-sync reports that src and the project mirror agree, and no file of the mirror folder is staged",
    "M6": "a parametrized static test over the four consumers",
    "M7": "and the names empty, null, HEAD and None never give True",
}
for k, a in ANCHORS.items():
    assert plan.count(a) == 1, (k, plan.count(a))
M1_PICK = [0, 1, 5, 6, 7, 8, 9, 10]
lines = []
for f in mv["merged_findings"]:
    cites = f["citations"]
    if f["id"] == "M1":
        cites = [cites[i] for i in M1_PICK]
    out_c = []
    for c in cites[:8]:
        d = {"role": "spec" if c["path"].endswith("source.md") else "plan", "path": c["path"], "line_start": c["line_start"], "line_end": c["line_end"]}
        out_c.append(d)
    g = f["grade"]
    obj = {"id": f["id"], "severity": "MINOR" if g == "note" else "MAJOR", "blocking": g == "blocking", "category": f["category"],
           "lens": "reflect-pre", "claim": f["claim"], "refs": ["REQ-1153001", "REQ-1153002"] if f["id"] == "M3" else [], "citations": out_c}
    assert len(obj["claim"]) <= 300, f["id"]
    if f["id"] in ANCHORS:
        obj["anchor"] = ANCHORS[f["id"]]
    lines.append(json.dumps(obj, separators=(",", ":")))
text = (O / "REPORT.md").read_text().rstrip("\n")
assert "## Findings block" not in text
text += "\n\n## Findings block\n\nThe merged findings in findings-v2 form (blocking = M1, Medium = M2 to M7, Note = M8 to M10). The `anchor` of a repairable finding is an exact, unique string of the plan.\n\n```findings-v2\n" + "\n".join(lines) + "\n```\n"
(O / "REPORT.md").write_text(text)
print(len(lines), "findings appended")
