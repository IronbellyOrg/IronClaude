"""Pass or refuse the saved cases and their list.

Run: uv run python .dev/eval-workspaces/exp-find-then-disprove/check_cases.py [--full] [<cases folder>]
The default cases folder is `cases/` beside this file. Exit code 0: every case passed.
1: one line per refusal (code, case, sentence). 2: wrong usage, or a list that cannot be read.
"""

import sys
from pathlib import Path

from ftd import casecheck, formats


def main(arguments):
    rest = [argument for argument in arguments if argument != "--full"]
    if len(rest) > 1 or any(argument.startswith("-") for argument in rest):
        print("usage: check_cases.py [--full] [<cases folder>]", file=sys.stderr)
        return 2
    folder = Path(rest[0]) if rest else Path(__file__).resolve().parent / "cases"
    try:
        found = casecheck.check_list(folder, full="--full" in arguments)
        passed = len(casecheck.load_list(folder)[0]) - 1  # the header is no case
    except (formats.FormatError, UnicodeDecodeError, OSError, RecursionError) as error:
        # FormatError and UnicodeDecodeError are ValueError: named, so that no other error is hidden.
        # RecursionError: a list line nested too deeply for the JSON reader.
        print(f"{folder}: the case list cannot be read: {error}", file=sys.stderr)
        return 2
    for refusal in found:
        print(refusal.code, refusal.case, refusal.sentence)
    if not found:
        print(f"{passed} cases passed")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
