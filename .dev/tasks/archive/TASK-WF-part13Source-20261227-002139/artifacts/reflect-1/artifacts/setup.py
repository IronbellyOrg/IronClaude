"""Set up this review run: copy the helper scripts of the first part 13 plan review and adapt them to this package.

Run from the checkout root: uv run --no-project python <this file>
"""
import os
import re

OLD_NAME = "TASK-WF-part13Source-20261226-230724"
NEW_NAME = "TASK-WF-part13Source-20261227-002139"
SRC = f".dev/tasks/archive/{OLD_NAME}/artifacts/reflect-1/artifacts"
O = f".dev/tasks/to-do/{NEW_NAME}/artifacts/reflect-1"
DST = f"{O}/artifacts"

# source.md requirement lines of the amended part 13 (whole lines). Line 23 is only a pointer to line 36.
ROWS = "ROWS = [(n, None, None) for n in (9, 13, 14, 15, 16, 17, 21, 22, 24, 25, 33, 34, 35, 36, 38, 40)]\n"

for d in ("reviewer-briefs", "reviewer-cards", "panel/cards", "adversarial/adversarial"):
    os.makedirs(f"{O}/{d}", exist_ok=True)
for name in ("snapshot.py", "coverage.py", "wave0.sh", "panel_resolve.sh", "panel_cmd.sh", "wave5.sh", "debate_setup.sh"):
    text = open(f"{SRC}/{name}", encoding="utf-8").read()
    text = text.replace(OLD_NAME, NEW_NAME)
    text = text.replace("reflect-pre-part13Source-1", "reflect-pre-part13Source-4")
    if name == "coverage.py":
        text = re.sub(r"ROWS = \[.*?\]\n", lambda m: ROWS, text, count=1)
    open(f"{DST}/{name}", "w", encoding="utf-8").write(text)
    print("wrote", name, OLD_NAME in text)
