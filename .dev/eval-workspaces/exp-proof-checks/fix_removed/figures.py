"""The two figures of check 1 that `score.py` needs, from the rows of one frozen round (issue 1672, part 09)."""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

if __package__ in (None, ""):  # run as a script: the experiment folder holds `common`
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import common


def figures(rows: list, cases: list, freeze: str) -> dict:
    """Weakened tests caught and the median seconds of a case; a row of another freeze never counts."""
    rows = [row for row in rows if row["freeze"] == freeze]
    scored = [row for row in rows if row["role"] == "scored"]
    if missing := set(cases) - {row["case"] for row in scored}:
        raise ValueError(f"{len(missing)} scored cases have no row for {freeze}")
    last = {row["case"]: row["seconds"] for row in scored if row["state"] in ("ok", "left_out")}
    seconds = [last[case] for case in cases if case in last]
    if not seconds:
        raise ValueError(f"no scored case has a time for {freeze}")
    caught = {row["case"] for row in rows
              if row["role"] == "control" and row["state"] == "ok" and row["case"].endswith(":weakened")}
    return {"plants_caught": len(caught), "median_added_seconds": statistics.median(seconds)}


def main(argv: list[str] | None = None, root: Path = common.ROOT) -> int:
    parser = argparse.ArgumentParser(prog="figures.py")
    parser.add_argument("--round", type=int, required=True)
    round_ = parser.parse_args(argv).round
    try:
        common.verify("fix_removed", round_, root)
        cases = json.loads((root / "fix_removed" / "cases.json").read_text(encoding="utf-8"))["scored"]
        saved = (root / "results" / "fix_removed.jsonl").read_text(encoding="utf-8").splitlines()
        found = figures([json.loads(line) for line in saved], cases, f"fix_removed-{round_}")
    except (ValueError, OSError) as err:
        print(f"figures.py: {err}", file=sys.stderr)
        return 1
    out = root / "results" / f"fix_removed.round{round_}.figures.json"
    out.write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")
    print(out.read_text(encoding="utf-8"), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
