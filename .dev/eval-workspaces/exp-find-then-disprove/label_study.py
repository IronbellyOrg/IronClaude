"""The labelling of a scored study: the reader's sheet, the label records and the long files.

Run from the checkout that holds the study:
`uv run python .dev/eval-workspaces/exp-find-then-disprove/label_study.py sheet --study <name>`,
then `labels --study <name> --answers <file>` and `large --study <name>`. An answers file holds one
JSON object a line with `entry`, `answer` (yes, no or unsure), `reader` and `date`.
Exit code 0: done. 1: refused. 2: any other error.
"""

import sys

from ftd import labels

if __name__ == "__main__":
    sys.exit(labels.main(sys.argv[1:]))
