"""Run the pilot: a few unscored calls over the pilot cases, before any freeze.

`uv run python .dev/eval-workspaces/exp-find-then-disprove/run_pilot.py --study <name> --model <id> --effort <level>`,
where the name starts with `pilot`, with `--upstream <url>` when the gateway is not found by itself.
Run it again after a stop to make the missing calls. Exit code 0: done. 1: refused or stopped, or no
usable report. 2: any other error.
"""

import sys

from ftd import pilot

if __name__ == "__main__":
    sys.exit(pilot.main(sys.argv[1:]))
