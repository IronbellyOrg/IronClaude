"""Freeze a study, verify it, check that its scored run may start, or list every marker.

Run: uv run python .dev/eval-workspaces/exp-find-then-disprove/freeze_study.py followed by one of
`freeze --study <name>`, `verify --study <name>`, `check-start --study <name>`, `markers`.
Exit code 0: done or passed. 1: refused, or a file differs. 2: wrong usage or any error.
"""

import sys

from ftd import freeze

if __name__ == "__main__":
    sys.exit(freeze.main(sys.argv[1:]))
