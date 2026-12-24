"""Save the closed reviewer template of one task with its slots filled.

Usage: make_review_prompt.py <task number> <start sha> [new file ...] -- [tracked path ...]
"""

import os
import pathlib
import re
import subprocess
import sys

PKG = pathlib.Path(__file__).resolve().parent.parent
number, start = sys.argv[1], sys.argv[2]
cut = sys.argv.index("--")
new_files, tracked = sys.argv[3:cut], sys.argv[cut + 1 :]
plan = (PKG / f"{PKG.name}.md").read_text()
task = re.search(rf"^## Task {number}:.*?(?=^## |\Z)", plan, re.S | re.M).group(0)
head, criteria = task.split("Acceptance criteria:\n")
numbered = [f"T{number}.AC{i}: {line[2:]}" for i, line in enumerate((x for x in criteria.splitlines() if x.startswith("- ")), 1)]
brief = head + "Acceptance criteria:\n" + "\n".join(numbered)
constraints = re.search(r"^## Constraints\n.*?(?=^## )", plan, re.S | re.M).group(0)
def git_diff(*revisions):
    return subprocess.run(["git", "diff", *revisions, "--", *tracked], capture_output=True, text=True, check=True).stdout


# TREE rebuilds an earlier review's prompt from its pinned tree.
diff = git_diff(start, *os.environ.get("TREE", "").split())
for name in new_files:
    diff += f"\nNew file {name} (full contents):\n{pathlib.Path(name).read_text()}"
ref = pathlib.Path.home() / ".claude/skills/sc-implement-protocol/refs/qa.md"
fence = chr(96) * 3
template = re.search(rf"## Subagent prompt.*?\n{fence}\n(Review one task.*?)\n{fence}\n", ref.read_text(), re.S).group(1)
delta = git_diff(os.environ["DELTA_FROM"]) if os.environ.get("DELTA_FROM") else ""
slots = {"task_brief": brief, "global_constraints": constraints, "start_sha": start, "diff": diff, "delta_diff": delta,
         "prior_findings": os.environ.get("PRIOR", ""), "recheck_list": os.environ.get("RECHECK", "")}
text = re.sub(r"\{(task_brief|global_constraints|start_sha|diff|delta_diff|prior_findings|recheck_list)\}", lambda m: slots[m.group(1)], template)
out = PKG / "artifacts/retries" / f"T{number}" / f"prompt-{os.environ.get('ATTEMPT', '1')}-1.md"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(f"{start}\n{text}\n")
print(out, len(text))
