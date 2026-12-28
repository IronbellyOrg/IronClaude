"""Score a study from its saved records and write the result file.

Run: uv run python .dev/eval-workspaces/exp-find-then-disprove/score_study.py --cases <file> --rows <file>
--checks <file> --labels <file> --freeze <file> --rule <file> --markers <folder> --results <folder> --out <file>
Exit code 0: a result was written (PASS or FAIL). 1: no verdict yet. 2: bad input or wrong usage.
"""

import sys

from ftd import score

if __name__ == "__main__":
    sys.exit(score.main(sys.argv[1:]))
