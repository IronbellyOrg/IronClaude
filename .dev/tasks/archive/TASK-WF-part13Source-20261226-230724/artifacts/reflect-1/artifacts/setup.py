"""Set up this review run: copy the helper scripts of the part 05 plan review and adapt them to this package.

Run from the checkout root: uv run --no-project python <this file>
The two helpers that read a helper agent's session record (extract_card.py, save_card.sh, save_round.sh) are not copied:
the coordinator ruled on 2026-12-26 22:25 UTC that a script must not carry a path the session guard refuses.
"""
import os
import re

OLD_NAME = "TASK-WF-part05Source-20261226-102847"
NEW_NAME = "TASK-WF-part13Source-20261226-230724"
SRC = f".dev/tasks/archive/{OLD_NAME}/artifacts/reflect-1/artifacts"
O = f".dev/tasks/to-do/{NEW_NAME}/artifacts/reflect-1"
DST = f"{O}/artifacts"

# source.md requirement lines of part 13 (whole lines). Line 33 ("No.") has no content word and is covered by the row of line 29's section in the card.
ROWS = "ROWS = [(n, None, None) for n in (9, 13, 14, 15, 16, 17, 21, 22, 23, 24, 25, 29)]\n"

for d in ("reviewer-briefs", "reviewer-cards", "panel/cards", "adversarial/adversarial"):
    os.makedirs(f"{O}/{d}", exist_ok=True)
for name in ("snapshot.py", "coverage.py", "wave0.sh", "panel_resolve.sh", "panel_cmd.sh", "wave5.sh"):
    text = open(f"{SRC}/{name}", encoding="utf-8").read()
    text = text.replace(OLD_NAME, NEW_NAME)
    text = text.replace("reflect-pre-part05Source-1", "reflect-pre-part13Source-1")
    if name == "coverage.py":
        text = re.sub(r"ROWS = \[\n.*?\n\]\n", lambda m: ROWS, text, count=1, flags=re.S)
    open(f"{DST}/{name}", "w", encoding="utf-8").write(text)
    print("wrote", name, OLD_NAME in text)
