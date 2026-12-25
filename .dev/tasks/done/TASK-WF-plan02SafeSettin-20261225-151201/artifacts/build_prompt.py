"""Assemble one saved reviewer prompt for this package from fixed pieces.

usage: build_prompt.py <task> <start sha> <brief first> <brief last> <ac first> <ac last> <slots file> <out>

The task brief and the acceptance criteria are plan lines copied byte for byte
(1-based, inclusive). The slots file holds the diff description, then a line
`---DEPENDENTS---`, then the dependents text, and optionally a line
`---PRIOR---` followed by earlier blocking finding lines. Everything else is
the closed template, taken from the saved prompt of the previous package.
"""

import sys
from pathlib import Path

PKG = Path(__file__).resolve().parents[1]
ROOT = PKG.parents[3]
PLAN = PKG / f"{PKG.name}.md"
MODEL = (
    ROOT
    / ".dev/tasks/done/TASK-WF-plan01SafeSkillR-20261225-070211"
    / "artifacts/retries/T1/prompt-1-1.md"
)
CONSTRAINTS = (19, 31)
CHECKED_AT = "2026-12-25T15:23:00Z"
# Used from Task 2 on (the Task 1 prompt was assembled before this note existed).
UNTRACKED_NOTE = (
    "\nNote on reading that diff: the start snapshot holds the files that are "
    "untracked in this checkout, so `git diff <start sha>` prints an untracked "
    "file as deleted when the task did not change it, and prints only the "
    "change when the task did. tests/cli/test_settings_write_safety.py is such "
    "an untracked file; Read it from disk for its current text."
)


def main(argv):
    task, sha = argv[1], argv[2]
    b1, b2, a1, a2 = (int(x) for x in argv[3:7])
    slots, out = Path(argv[7]).read_text(encoding="utf-8"), Path(argv[8])
    plan = PLAN.read_text(encoding="utf-8").split("\n")
    model = MODEL.read_text(encoding="utf-8").split("\n")
    prior = ""
    if "\n---PRIOR---\n" in slots:
        slots, prior = slots.split("\n---PRIOR---\n", 1)
    diff, dependents = slots.split("\n---DEPENDENTS---\n", 1)
    acs = [line[2:] for line in plan[a1 - 1 : a2] if line.startswith("- ")]
    tail_at = model.index("Do not trust the implementer's report.")
    lines = [
        sha,
        "Review one task for spec compliance.",
        "",
        f"Task brief: (plan: {PLAN}, repository root: {ROOT})",
        *plan[b1 - 1 : b2],
        "",
        "AC ids:",
        *[f"T{task}.AC{k} = {text}" for k, text in enumerate(acs, 1)],
        "Global constraints: " + "\n".join(plan[CONSTRAINTS[0] - 1 : CONSTRAINTS[1]]),
        f"Start sha: {sha}",
        "Diff against the start snapshot: " + diff.strip("\n") + UNTRACKED_NOTE,
        "",
        "Codegraph context",
        "index_state: fresh",
        f"checked_at: {CHECKED_AT}",
        f"worktree_root: {ROOT}",
        f"projectPath: {ROOT}",
        "call codegraph only when index_state: fresh, never to widen scope",
        "Dependents not in the diff: " + dependents.strip("\n"),
        "Delta diff from the previous reviewed tree (empty on the first review): ",
        "Earlier blocking findings of this start (empty on the first review): "
        + prior.strip("\n"),
        "Saved-probe re-check hit locations (may be empty): ",
        "",
        *model[tail_at:],
    ]
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"{out}: {len(lines)} lines, {len(acs)} acceptance criteria")


if __name__ == "__main__":
    main(sys.argv)
