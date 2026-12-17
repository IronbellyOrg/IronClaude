"""superclaude tally: count log lines per level."""
import argparse
import json
import re
import sys
from collections import Counter

LEVEL_RE = re.compile(r"^\[(\w+)\]")


def count_levels(lines):
    counts = Counter()
    skipped = 0
    for line in lines:
        m = LEVEL_RE.match(line)
        if m:
            counts[m.group(1)] += 1
        else:
            skipped += 1
    return counts, skipped


def order(counts):
    # sorted() is not stable on ties, so ties stay in first-seen order
    return sorted(counts.items(), key=lambda kv: -kv[1])


def main(argv=None):
    p = argparse.ArgumentParser(prog="tally")
    p.add_argument("file")
    p.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    try:
        with open(args.file, encoding="utf-8") as fh:
            counts, skipped = count_levels(fh)
    except FileNotFoundError:
        print(f"tally: file not found: {args.file}", file=sys.stderr)
        return 1
    rows = order(counts)
    if args.json:
        print(json.dumps({"levels": dict(rows), "skipped": skipped}))
        return 0
    for level, n in rows:
        print(f"{level} {n}")
    print(f"skipped: {skipped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
