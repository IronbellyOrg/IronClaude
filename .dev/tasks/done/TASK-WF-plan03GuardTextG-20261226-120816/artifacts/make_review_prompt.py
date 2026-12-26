"""Fill the closed reviewer template of the implement protocol (refs/qa.md) and save it.

usage: make_review_prompt.py <qa.md> <out> <start sha> <brief> <constraints> <diff> [<delta> <prior> <recheck>]
"""

import sys
from pathlib import Path

qa, out, start, brief, constraints, diff = sys.argv[1:7]
delta, prior, recheck = (sys.argv[7:10] + ["", "", ""])[:3]
text = Path(qa).read_text()
section = text.split("## Subagent prompt (when not inline)", 1)[1]
template = section.split("```\n", 2)[1]
assert template.startswith("Review one task for spec compliance."), template[:60]
slots = {
    "{task_brief}": brief,
    "{global_constraints}": constraints,
    "{start_sha}": start,
    "{diff}": diff,
    "{delta_diff}": delta,
    "{prior_findings}": prior,
    "{recheck_list}": recheck,
}
for key, value in slots.items():
    assert template.count(key) == 1, key
    template = template.replace(key, value)
Path(out).write_text(start + "\n" + template)
print(out)
