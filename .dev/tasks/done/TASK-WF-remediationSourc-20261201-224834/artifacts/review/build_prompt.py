"""Fill the seven slots of the closed review template (refs/qa.md) and save the prompt.

usage: build_prompt.py <pkg> <task id> <k> <j> <start sha> <slots json file>
The slots file holds task_brief, global_constraints, diff, delta_diff, prior_findings,
recheck_list (start_sha comes from the argument). The reviewer file is
<pkg>/artifacts/review/T<id>-prompt-<k>-<j>.md; the saved prompt is
<pkg>/artifacts/retries/T<id>/prompt-<k>-<j>.md with the start sha on line 1.
"""
import json
import sys
from pathlib import Path

pkg, tid, k, j, start, slots_file = sys.argv[1:7]
pkg = Path(pkg)
tpl = (pkg / "artifacts/review/prompt_template.txt").read_text(encoding="utf-8")
slots = json.loads(Path(slots_file).read_text(encoding="utf-8"))
slots["start_sha"] = start
for name in (
    "task_brief",
    "global_constraints",
    "start_sha",
    "diff",
    "delta_diff",
    "prior_findings",
    "recheck_list",
):
    tpl = tpl.replace("{" + name + "}", slots.get(name, ""), 1)
out = pkg / f"artifacts/review/T{tid}-prompt-{k}-{j}.md"
out.write_text(tpl, encoding="utf-8")
saved = pkg / f"artifacts/retries/T{tid}/prompt-{k}-{j}.md"
saved.parent.mkdir(parents=True, exist_ok=True)
if saved.exists():
    sys.exit(f"saved prompt exists, never overwritten: {saved}")
saved.write_text(start + "\n" + tpl, encoding="utf-8")
print(out)
print(saved)
