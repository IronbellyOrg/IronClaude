"""Run the early-exit pipe pattern of the new static test on a script text.

Usage (from the repository root): uv run python <this file> <script path>
"""

import sys
from pathlib import Path

sys.path.insert(0, ".")
from tests.skills.test_closeout_protocol import early_exit_pipes  # noqa: E402

text = Path(sys.argv[1]).read_text(encoding="utf-8")
hits = early_exit_pipes(text)
for n, line in hits:
    print(f"{n}: {line}")
print(f"hits={len(hits)}")
