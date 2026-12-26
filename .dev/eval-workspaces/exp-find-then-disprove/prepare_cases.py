"""Prepare the cases: the candidate list of a clone, the seeded draw and the trimmed task text.

Run: uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py candidates --out <file> [--repo <folder>]
     uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py draw --seed <integer> --candidates <file> [--rejections <file>] --out <file>
     uv run python .dev/eval-workspaces/exp-find-then-disprove/prepare_cases.py trim --plan <file> --task <id> [--drop <label>]... --out <file>
`candidates` writes the candidate file of a clone (default: the clone that holds this file) and prints
the counts, one per line. `draw` writes the draw file and prints one line of numbers. `trim` writes
the text of task.md and prints one line per removal (label and reason) and one line with the two counts.
Exit code 0: the file was written. 1: the draw or the trimming failed; the output file is neither
written nor changed. 2: wrong usage, a folder that is no git repository, or a file that cannot be
read or written. On 1 and 2: one line on the error stream.
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

from ftd import candidates, draw, formats, trim

ERRORS = (candidates.CandidateError, formats.FormatError, UnicodeDecodeError, OSError, RecursionError)
FAILURES = (draw.DrawError, trim.TrimError)


class _Parser(argparse.ArgumentParser):
    def error(self, message):  # one line, where argparse would print its usage text first
        print(f"prepare_cases.py: {' '.join(message.split())}", file=sys.stderr)
        raise SystemExit(2)


def _candidates(options):
    records, counts = candidates.build(options.repo)
    formats.write_records(options.out, candidates.FORMAT, records)
    for name, number in counts:
        print(name, number)
    return 0


def _draw(options):
    found = formats.read_records(options.candidates, candidates.FORMAT)
    # `is not None`: an empty value (an unset shell variable) must fail, not count as "no rejections"
    rejections = formats.read_records(options.rejections, "ftd-rejection/1") if options.rejections is not None else []
    records = draw.assign(found, options.seed, rejections)
    formats.write_records(options.out, draw.FORMAT, records)
    slots = Counter(record["package"] for record in records if record["id"])
    uses = Counter(record["use"] for record in records)
    two = sum(number == 2 for number in slots.values())
    print("slots", sum(slots.values()), "packages-with-two-slots", two, "spare", uses["spare"], "rejected", uses["rejected"])
    return 0


def _trim(options):
    plan = Path(options.plan).read_bytes().decode("utf-8")  # as bytes: every kept bullet is copied byte for byte
    found = trim.trim(plan, options.task, options.drop)
    Path(options.out).write_bytes(found.text.encode("utf-8"))
    for label, reason in found.removals:
        print(label, reason)
    print("criteria_removed", found.criteria_removed, "constraints_removed", found.constraints_removed)
    return 0


def main(arguments):
    parser = _Parser(prog="prepare_cases.py", allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("candidates", allow_abbrev=False)
    command.add_argument("--out", required=True)
    command.add_argument("--repo", default=Path(__file__).resolve().parent)
    command.set_defaults(run=_candidates)
    command = commands.add_parser("draw", allow_abbrev=False)
    command.add_argument("--seed", required=True, type=int)
    command.add_argument("--candidates", required=True)
    command.add_argument("--rejections")
    command.add_argument("--out", required=True)
    command.set_defaults(run=_draw)
    command = commands.add_parser("trim", allow_abbrev=False)
    command.add_argument("--plan", required=True)
    command.add_argument("--task", required=True)
    command.add_argument("--drop", action="append", default=[])
    command.add_argument("--out", required=True)
    command.set_defaults(run=_trim)
    options = parser.parse_args(arguments)
    try:
        return options.run(options)
    except FAILURES + ERRORS as error:  # named, as in check_cases.py, so that no other error is hidden
        print(f"prepare_cases.py: {' '.join(str(error).split())}", file=sys.stderr)
        return 1 if isinstance(error, FAILURES) else 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
