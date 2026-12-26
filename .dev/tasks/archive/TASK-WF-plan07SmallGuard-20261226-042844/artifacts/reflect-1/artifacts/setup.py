"""Set up this review run: copy the helper scripts of the earlier plan review and adapt them to this package.

Run from the checkout root: uv run python <this file>
"""
import os
import re

OLD_P = ".dev/tasks/archive/TASK-WF-plan06UpdateList-20261225-233416"
OLD_NAME = "TASK-WF-plan06UpdateList-20261225-233416"
NEW_NAME = "TASK-WF-plan07SmallGuard-20261226-042844"
SRC = OLD_P + "/artifacts/reflect-1/artifacts"
DST = f".dev/tasks/to-do/{NEW_NAME}/artifacts/reflect-1/artifacts"

ROWS = '''ROWS = [
    (15, None, None),
    (19, None, None),
    (20, None, None),
    (21, None, None),
    (25, None, None),
    (26, None, None),
    (27, None, None),
    (29, None, None),
    (45, None, None),
    (46, None, None),
    (54, None, None),
    (55, None, None),
    (56, None, None),
    (57, None, None),
    (61, "Never run the installer", "real `~/.claude`."),
    (61, "Every run and every test", "is imported."),
    (61, "Never run `superclaude install`", "at all."),
    (62, "`superclaude install`, `update` and `doctor`", "on this machine."),
    (62, "No test uses the network", "`claude` program."),
    (63, "run the new tests before the fix", "pull request."),
    (64, "New tests go in new files", "where possible."),
    (64, "Nobody edits", "`tests/unit/test_cli_install.py`"),
    (65, None, None),
    (66, "Merge `origin/integration`", "before each commit"),
    (67, None, None),
    (68, None, None),
    (69, None, None),
    (78, "Issue 1785 also changes", "pull request open."),
    (94, "This deliverable goes first", "after it."),
    (98, "Here each installer", "missing warning."),
]
'''

for name in ("snapshot.py", "extract_card.py", "coverage.py", "wave0.sh", "panel_resolve.sh", "panel_cmd.sh"):
    text = open(f"{SRC}/{name}", encoding="utf-8").read()
    text = text.replace(".dev/tasks/to-do/" + OLD_NAME, ".dev/tasks/to-do/" + NEW_NAME)
    text = text.replace("reflect-pre-plan06UpdateList-1", "reflect-pre-plan07SmallGuard-1")
    if name == "coverage.py":
        text = re.sub(r"ROWS = \[\n.*?\n\]\n", lambda m: ROWS, text, count=1, flags=re.S)
    if name == "panel_resolve.sh":
        text = "\n".join(l for l in text.split("\n") if "checks" not in l)
    open(f"{DST}/{name}", "w", encoding="utf-8").write(text)
    print("wrote", name, OLD_NAME in text)
