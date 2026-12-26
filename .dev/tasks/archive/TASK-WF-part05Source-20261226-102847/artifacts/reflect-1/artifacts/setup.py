"""Set up this review run: copy the helper scripts of the earlier plan review and adapt them to this package.

Run from the checkout root: uv run python <this file>
"""
import re

OLD_NAME = "TASK-WF-plan07SmallGuard-20261226-042844"
NEW_NAME = "TASK-WF-part05Source-20261226-102847"
SRC = f".dev/tasks/archive/{OLD_NAME}/artifacts/reflect-1/artifacts"
DST = f".dev/tasks/to-do/{NEW_NAME}/artifacts/reflect-1/artifacts"

# (source.md line, start marker or None for the whole line, end marker)
ROWS = '''ROWS = [
    (15, None, None),
    (19, None, None),
    (20, None, None),
    (21, None, None),
    (22, None, None),
    (23, None, None),
    (24, None, None),
    (26, None, None),
    (32, None, None),
    (36, None, None),
    (38, "It counts only when", "talks to the server)."),
    (42, None, None),
    (43, None, None),
    (44, None, None),
    (46, None, None),
    (52, "Before any key code is written", "environment values."),
    (52, "Show that the server receives", "from loading."),
    (52, "Record the Claude Code", "version."),
    (54, None, None),
    (56, "Only the key change stops", "stay as they are."),
    (56, "C-0531 (the key", "to the coordinator."),
    (56, "The rest of this work", "still ships."),
    (60, None, None),
    (66, None, None),
    (67, None, None),
    (68, None, None),
    (69, None, None),
    (70, None, None),
    (71, None, None),
    (72, None, None),
    (76, "**A dry run returns success", "what is missing."),
    (77, None, None),
    (78, None, None),
    (79, "After this change they cannot", "pull request."),
    (81, None, None),
    (85, "`_run_command` (", "list directly."),
    (87, "The function returns exit code 127", "at start."),
    (88, "The second function that starts programs", "stays"),
    (89, None, None),
    (95, None, None),
    (96, None, None),
    (97, None, None),
    (98, None, None),
    (99, "The message says to keep", "Claude Code starts"),
    (106, None, None),
    (107, "First move its one unique line", "file header."),
    (128, None, None),
    (129, None, None),
    (130, None, None),
    (131, None, None),
    (141, None, None),
    (142, None, None),
    (143, None, None),
    (144, None, None),
    (145, None, None),
    (146, None, None),
    (147, None, None),
    (148, None, None),
    (149, None, None),
    (150, None, None),
    (151, None, None),
    (152, None, None),
    (153, None, None),
    (154, None, None),
    (155, None, None),
    (156, None, None),
    (157, None, None),
    (158, None, None),
    (162, "Never run the installer", "real `~/.claude`."),
    (162, "Every run and every test", "is imported."),
    (162, "No test uses the network", "`claude` program."),
    (163, None, None),
    (164, "Run the new tests before the fix", "pull request."),
    (165, "New tests go in new files", "where possible."),
    (165, "Nobody edits", "`tests/unit/test_cli_install.py`"),
    (166, "When a later deliverable", "pull request."),
    (167, "Merge `origin/integration`", "before each commit"),
    (168, None, None),
    (169, None, None),
    (181, None, None),
    (200, None, None),
    (204, "Add to this part's plan", "stays a follow-up."),
    (215, None, None),
    (219, "Whether it may be run", "that step is run"),
    (219, "the plan must make the proof", "cannot be run."),
]
'''

for name in ("snapshot.py", "extract_card.py", "coverage.py", "wave0.sh", "panel_resolve.sh", "panel_cmd.sh", "save_round.sh", "wave5.sh"):
    text = open(f"{SRC}/{name}", encoding="utf-8").read()
    text = text.replace(OLD_NAME, NEW_NAME)
    text = text.replace("reflect-pre-plan07SmallGuard-1", "reflect-pre-part05Source-1")
    if name == "coverage.py":
        text = re.sub(r"ROWS = \[\n.*?\n\]\n", lambda m: ROWS, text, count=1, flags=re.S)
    open(f"{DST}/{name}", "w", encoding="utf-8").write(text)
    print("wrote", name, OLD_NAME in text)
