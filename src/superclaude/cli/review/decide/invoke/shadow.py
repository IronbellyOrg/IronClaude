"""`review decide shadow-tally`: the weekly table of the side-by-side results (issue 917).

It reads the results files at a git ref (default `origin/integration`) with `git ls-tree`,
`git show` and, when `.dev` is a submodule, `git rev-parse` only, and writes one file, the one
`--out` names. The lines are those of
`asks decide shadow-record` (`docs/reference/decision-ledger.md`, "Side-by-side results").
Standard library only.

A day count is the number of calendar days from the first ask's date to the last, both counted.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import subprocess
import sys
from collections import Counter
from datetime import date
from pathlib import Path
from statistics import median
from typing import Any

FOLDER = ".dev/decide/shadow"
VERSION = 1
# the column names call a `standard` run "default"
SOURCES = (("quick", "quick"), ("standard", "default"), ("deep", "deep"))
COLUMNS = (
    "login",
    "ask_id",
    "complexity",
    "answer_quick",
    "answer_default",
    "answer_deep",
    "answer_human",
    "tokens_quick",
    "time_quick_s",
    "tokens_default",
    "time_default_s",
    "tokens_deep",
    "time_deep_s",
    "time_human_s",
)
MIN_DAYS, MIN_ANSWERED = 7, 30  # the exit rule of the trial (SH-3)
FAILED = "failed"


class TallyError(ValueError):
    pass


# A local copy of the read-only guard of ``eval/_proc.py``: this module imports nothing of
# ``superclaude``, and that guard refuses the ``-C <folder>`` pair used here.
_READ_VERBS = ("ls-tree", "show", "rev-parse")
_WRITE_WORDS = frozenset(
    "create edit close comment merge delete reopen review ready lock unlock transfer add rm "
    "set-url prune --method --input --field --raw-field --output".split()
)
_WRITE_SHORT_FLAGS = ("-X", "-f", "-F")


def _check_read_only(args: tuple[str, ...]) -> None:
    words = args[2:] if args[:1] == ("-C",) else args
    if not words or words[0] not in _READ_VERBS:
        raise TallyError(f"refusing a git command that is not a read: {words[:1]}")
    for word in words[1:]:
        if word.split("=", 1)[0] in _WRITE_WORDS or word.startswith(_WRITE_SHORT_FLAGS):
            raise TallyError(f"refusing a write word or flag: {word}")


def _git(*args: str) -> str:
    _check_read_only(args)
    done = subprocess.run(  # a bad byte spoils its own line, not the whole tally
        ["git", *args],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if done.returncode != 0:
        verb = args[2] if args[0] == "-C" else args[0]
        raise TallyError(f"git {verb} failed: {done.stderr.strip()}")
    return done.stdout


def _line(text: str) -> dict[str, Any] | None:
    """One results line, or None when it is malformed or of a newer version."""
    try:
        data = json.loads(text)
    except ValueError:
        return None
    if not (isinstance(data, dict) and data.get("v") == VERSION):
        return None
    runs = data.get("runs")
    if not (isinstance(data.get("ask_hash"), str) and isinstance(runs, list)):
        return None
    if not all(
        isinstance(r, dict) and isinstance(r.get("pipeline"), str) for r in runs
    ):
        return None
    at = data.get("asked_at")
    if at is not None:
        try:
            date.fromisoformat(str(at)[:10])
        except ValueError:
            return None
    return data


def read(ref: str, since: str | None = None) -> tuple[list[dict], int]:
    """`(lines with their login, number of lines skipped)` of the results files at `ref`."""
    if ref.startswith("-"):
        raise TallyError(f"not a ref: {ref}")
    folder, where = FOLDER, ()
    if _git("ls-tree", "--full-tree", ref, "--", ".dev").startswith("160000 "):
        # .dev is its own repository: read the commit this ref records for it
        dev = Path(_git("rev-parse", "--show-toplevel").strip()) / ".dev"
        if not (dev / ".git").exists():
            raise TallyError(
                ".dev is not fetched; run: git submodule update --init --checkout .dev"
            )
        ref = _git("rev-parse", "--verify", f"{ref}:.dev").strip()
        folder, where = FOLDER.removeprefix(".dev/"), ("-C", str(dev))
    # -z: a name with other than plain characters comes as it is, not quoted
    names = _git(
        *where, "ls-tree", "-r", "-z", "--name-only", "--full-tree", ref, "--", folder
    )
    lines, skipped = [], 0
    for path in names.split("\0"):
        parts = path.removeprefix(f"{folder}/").split("/")
        if len(parts) != 2 or not path.endswith(".jsonl"):
            continue  # <folder>/<login>/<file>.jsonl
        for text in _git(*where, "show", f"{ref}:{path}").splitlines():
            if not text.strip():
                continue
            data = _line(text)
            if data is None:
                skipped += 1
            elif since is None or str(data.get("asked_at") or "")[:10] >= since:
                lines.append({**data, "login": parts[0]})
    return lines, skipped


def _runs(line: dict) -> dict[str, dict]:
    """The run of each depth; a later one wins."""
    return {r.get("pipeline"): r for r in line["runs"]}


def _cell(value: Any) -> Any:
    return "" if value is None else value


def row(line: dict) -> dict[str, Any]:
    """The CSV row of one line: a depth outside the pair stays empty."""
    out = dict.fromkeys(COLUMNS, "")
    out.update(
        login=line["login"],
        ask_id=line["ask_hash"],
        complexity=_cell(line.get("complexity")),
        answer_human=_cell(line.get("human")),
        time_human_s=_cell(line.get("human_s")),
    )
    for depth, name in SOURCES:
        run = _runs(line).get(depth)
        if run is not None:
            out[f"answer_{name}"] = run.get("pick_option_id") or FAILED
            out[f"tokens_{name}"] = _cell(run.get("tokens"))
            out[f"time_{name}_s"] = _cell(run.get("seconds"))
    return out


def table(lines: list[dict]) -> str:
    text = io.StringIO()
    writer = csv.DictWriter(text, COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(row(line) for line in lines)
    return text.getvalue()


def _median(values: list) -> Any:
    known = [v for v in values if isinstance(v, (int, float))]
    return median(known) if known else "unknown"


def counts(lines: list[dict]) -> tuple[int, int]:
    """`(days the records span, asks with a human answer)`."""
    days = sorted(str(x["asked_at"])[:10] for x in lines if x.get("asked_at"))
    span = 0
    if days:
        span = (date.fromisoformat(days[-1]) - date.fromisoformat(days[0])).days + 1
    answered = {x["ask_hash"] for x in lines if x.get("human") or x.get("answered_at")}
    return span, len(answered)


def summary(name: str, lines: list[dict]) -> list[str]:
    kinds = Counter(str(x.get("complexity")) for x in lines)
    days, answered = counts(lines)
    out = [
        f"## {name}",
        "asks per complexity: "
        + ", ".join(f"{k} {n}" for k, n in sorted(kinds.items())),
        f"days spanned: {days}; asks with a human answer: {answered}",
    ]
    for depth, label in SOURCES:
        held = [(x, _runs(x).get(depth)) for x in lines]
        held = [(x, r) for x, r in held if r is not None]
        if not held:
            continue
        good = [(x, r) for x, r in held if r.get("pick_option_id")]
        both = [(x, r) for x, r in good if x.get("human")]
        agreed = sum(r["pick_option_id"] == x["human"] for x, r in both)
        states = Counter(str(r.get("state")) for _, r in held)
        out.append(
            f"{label}: agrees with the human {agreed} of {len(both)}; median tokens "
            f"{_median([r.get('tokens') for _, r in good])}, median seconds "
            f"{_median([r.get('seconds') for _, r in good])}; failed {len(held) - len(good)}; "
            + "states: "
            + ", ".join(f"{k} {n}" for k, n in sorted(states.items()))
        )
    out.append(
        f"human: median seconds {_median([x.get('human_s') for x in lines])} (a run's "
        "seconds add up its calls, so the two are not comparable)"
    )
    return out


def report(lines: list[dict], skipped: int) -> str:
    out = [f"lines read: {len(lines)}; skipped (malformed or newer): {skipped}"]
    for login in sorted({x["login"] for x in lines}):
        out += summary(login, [x for x in lines if x["login"] == login])
    out += summary("everyone", lines)
    days, answered = counts(lines)
    met = "met" if days >= MIN_DAYS and answered >= MIN_ANSWERED else "not met"
    out.append(
        f"exit rule (at least {MIN_DAYS} days and {MIN_ANSWERED} answered asks): {met}"
    )
    return "\n".join(out) + "\n"


def shadow_tally_main(args: list[str]) -> None:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide shadow-tally", allow_abbrev=False
    )
    parser.add_argument("--since", help="keep asks first asked on or after YYYY-MM-DD")
    parser.add_argument("--ref", default="origin/integration", help="the ref to read")
    parser.add_argument(
        "--out", type=Path, help="write the CSV here instead of printing it"
    )
    ns = parser.parse_args(args)
    try:
        since = date.fromisoformat(ns.since).isoformat() if ns.since else None
        lines, skipped = read(ns.ref, since)
        text = table(lines)
        if ns.out:
            ns.out.write_text(text, encoding="utf-8")
        else:
            print(text)
        print(report(lines, skipped), end="")
    except (OSError, ValueError) as exc:
        print(f"bad input: {exc}", file=sys.stderr)
        sys.exit(2)
    sys.exit(0)
