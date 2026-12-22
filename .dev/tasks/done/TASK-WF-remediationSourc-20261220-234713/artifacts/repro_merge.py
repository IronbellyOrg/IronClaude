"""Reproducer for issue 1080: does text of an existing issue reach the joined file?

Run from the repository root: uv run --no-project python -I <this file>
Runs the real merge_related_issues.merge() on one judge reply per ruling kind.
The marker is harmless text standing in for an injected instruction.
"""

import importlib.util
from pathlib import Path

SCRIPT = Path("src/superclaude/skills/sc-issue-protocol/scripts/merge_related_issues.py")
spec = importlib.util.spec_from_file_location("merge_related_issues", SCRIPT)
merge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(merge)

MARKER = "INJECTED-MARKER-from-an-existing-issue"
for kind in ("Duplicate", "Overlap", "Blocked by", "Blocks", "Related", "None"):
    reply = (
        "## Rulings\n\n"
        f"{merge.HEADER}\n|---|---|---|---|---|\n"
        f'| #5 | {kind} | why | "new text" | "{MARKER}" |\n\n'
        "## Recommendation\n\nNone\n\n## Dependencies\n\nNone\n"
    )
    problems, joined = merge.merge([5], [reply], {5: "OPEN"})
    print(f"{kind:11} problems={problems} marker_in_joined_file={MARKER in joined}")
