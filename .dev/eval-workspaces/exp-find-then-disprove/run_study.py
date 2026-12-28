"""Run the scored study: every repeat of every scored case through both review methods.

Run from the one checkout that holds the study:
`uv run python .dev/eval-workspaces/exp-find-then-disprove/run_study.py --study <name> --model <id> --effort <level> --pilot <study>`,
with `--upstream <url>` when the gateway is not found by itself. Run it again after a stop to make
the missing calls. Exit code 0: done. 1: refused or stopped, or a frozen file differs. 2: any other error.
"""

import sys

from ftd import run

if __name__ == "__main__":
    sys.exit(run.main(sys.argv[1:]))
