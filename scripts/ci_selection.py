#!/usr/bin/env python3
"""Selection, completeness and measurement tooling for the Python 3.10 CI job (issue 1420).

Subcommands:

  inventory   list the test files that should run: the files under ``testpaths`` that match
              ``python_files`` (``pyproject.toml``), found by a directory walk without importing
              anything, minus every path of the ``exclusions`` of ``tests/ci_support/lanes.yaml``.
  ledger      validate the ledger or print it as a markdown table.
  partition   assign whole test files to shards from the timing record.
  timings     build the timing record from the recorder's timing files.
  check       completeness checks (plan, job, summary, compare).
  lane        print the pytest words of one lane of the lane table (used by ``make ci-lane``).
  trials      check the saved trial manifests (disjoint, complete list, still collecting).
  report      compare saved ``gh run view --json jobs`` files of a baseline and a candidate.

Exit codes:
  0  ok
  1  a check failed
  2  an input is unreadable or an argument is invalid

Run identity values (commit, run id, run attempt) are passed only as explicit arguments by the
subcommands that need them; nothing here reads the environment at start. Python 3.10 is the CI
interpreter, so there is no ``tomllib``: the two pytest settings are read from ``pyproject.toml`` with a
small line parser.
"""

from __future__ import annotations

import argparse
import ast
import fnmatch
import hashlib
import json
import math
import os
import re
import shlex
import statistics
import subprocess
import sys
import time
import warnings
from datetime import datetime
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tests.ci_support import lanes  # noqa: E402

EXIT_OK = 0
EXIT_FAILED = 1
EXIT_INPUT = 2

# pytest's default ``norecursedirs``.
NORECURSE = (
    ".*",
    "*.egg",
    "_darcs",
    "build",
    "CVS",
    "dist",
    "node_modules",
    "venv",
    "{arch}",
)


class InputError(Exception):
    """An input file is missing or unreadable (exit code 2)."""


# ----- inventory -----
def read_pytest_settings(root: Path = REPO_ROOT) -> tuple[list[str], list[str]]:
    """``testpaths`` and ``python_files`` of ``[tool.pytest.ini_options]`` in ``root/pyproject.toml``."""
    path = root / "pyproject.toml"
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise InputError(f"cannot read {path}: {exc}") from exc
    values: dict[str, list[str]] = {}
    in_section = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("["):
            in_section = stripped == "[tool.pytest.ini_options]"
            continue
        if in_section:
            match = re.match(
                r"(testpaths|python_files)\s*=\s*(\[.*\])\s*(#.*)?$", stripped
            )
            if match:
                values[match.group(1)] = list(ast.literal_eval(match.group(2)))
    if not values.get("testpaths"):
        raise InputError(f"{path}: no `testpaths` in [tool.pytest.ini_options]")
    return values["testpaths"], values.get("python_files", ["test_*.py"])


def _skipped_dir(directory: Path, name: str) -> bool:
    return (
        any(fnmatch.fnmatch(name, pattern) for pattern in NORECURSE)
        or (directory / "pyvenv.cfg").exists()
    )


def inventory(
    root: Path = REPO_ROOT, lanes_path: str | Path | None = None
) -> tuple[list[str], list[str]]:
    """Sorted repo-relative test files and the warnings (a missing exclusion path is a warning)."""
    testpaths, patterns = read_pytest_settings(root)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            table = lanes.load_lanes(lanes_path)
    except (OSError, ValueError) as exc:
        raise InputError(f"cannot read the lane table: {exc}") from exc
    excluded = {entry["path"] for entry in table["exclusions"]}
    notes = [
        f"warning: exclusion path {path} does not exist under {root}"
        for path in sorted(excluded)
        if not (root / path).exists()
    ]
    found: set[str] = set()
    for testpath in testpaths:
        base = root / testpath
        if base.is_file():
            found.add(testpath)
            continue
        for current, dirs, files in os.walk(base):
            current_path = Path(current)
            dirs[:] = sorted(d for d in dirs if not _skipped_dir(current_path / d, d))
            for name in files:
                if any(fnmatch.fnmatch(name, pattern) for pattern in patterns):
                    found.add((current_path / name).relative_to(root).as_posix())
    return sorted(found - excluded), notes


def _cmd_inventory(args: argparse.Namespace) -> int:
    files, notes = inventory(REPO_ROOT, args.lanes)
    for note in notes:
        print(note, file=sys.stderr)
    if args.json:
        print(json.dumps({"files": files, "warnings": notes}, indent=1))
    else:
        for path in files:
            print(path)
    return EXIT_OK


# ----- ledger -----
LEDGER_PATH = REPO_ROOT / "tests" / "ci_support" / "ledger.yaml"
ACTIONS = ("drop", "merge", "move", "reduce", "keep")
NOT_APPLICABLE = "not applicable (keep)"
PENDING_APPROVER = "pending: reviewer of this pull request"
# "owner: <name>, <date>": a guard against mistakes, the tool cannot tell who typed it.
OWNER_APPROVER = re.compile(r"owner: \S.*, \d{4}-\d{2}-\d{2}")
LATER_TRIGGERS = ("merge-only", "scheduled")


def load_ledger(path: str | Path | None = None) -> list[dict]:
    """The ledger rows; a file that holds only a comment loads as an empty list, never as ``None``."""
    source = Path(path) if path is not None else LEDGER_PATH
    try:
        data = yaml.safe_load(source.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        raise InputError(f"cannot read the ledger {source}: {exc}") from exc
    if data is None:
        return []
    if not isinstance(data, list):
        raise InputError(f"{source}: the ledger must be a list of rows")
    return data


def _blank(value: object) -> bool:
    return value is None or (isinstance(value, (str, list, dict)) and not value)


def _row_label(index: int, row: object) -> str:
    if isinstance(row, dict):
        ids = row.get("node_ids") or row.get("files")
        if isinstance(ids, list) and ids:
            return f"row {index} ({ids[0]})"
    return f"row {index}"


def _real_date(text: str) -> bool:
    """A date the calendar has: the pattern above only checks the digits' places."""
    try:
        datetime.fromisoformat(text)
    except ValueError:
        return False
    return True


def validate_rows(rows: list) -> list[str]:
    """Every problem of the ledger, each naming the row and the field; an empty list means valid."""
    problems: list[str] = []
    for index, row in enumerate(rows, start=1):
        label = _row_label(index, row)
        if not isinstance(row, dict):
            problems.append(f"{label}: a row must be a mapping")
            continue

        def need(field: str, why: str = "is required") -> None:
            if _blank(row.get(field)):
                problems.append(f"{label}: {field} {why}")

        if _blank(row.get("node_ids")) and _blank(row.get("files")):
            problems.append(f"{label}: node_ids or files is required")
        action = row.get("action")
        if action not in ACTIONS:
            problems.append(
                f"{label}: action {action!r} is unknown; expected one of {'|'.join(ACTIONS)}"
            )
            continue
        if action == "keep":
            for field in ("keep_reason_and_end", "destination", "approver"):
                need(field, "is required on a keep row")
            for field in ("protection_lost", "why_roi_too_low", "revert_path"):
                if row.get(field) != NOT_APPLICABLE:
                    problems.append(
                        f"{label}: {field} must be the literal {NOT_APPLICABLE!r} on a keep row"
                    )
            continue
        for field in (
            "protection_lost",
            "why_roi_too_low",
            "still_covered_by",
            "revert_path",
            "approver",
        ):
            need(field, f"is required on a {action} row")
        approver = row.get("approver")
        if not _blank(approver) and not (
            isinstance(approver, str)
            and OWNER_APPROVER.fullmatch(approver)
            and _real_date(approver[-10:])
        ):
            problems.append(
                f"{label}: only the owner approves a {action} row; approver must be "
                f"'owner: <name>, <YYYY-MM-DD>', not {approver!r}"
            )
        saved = row.get("time_saved")
        links = saved.get("run_links") if isinstance(saved, dict) else None
        seconds = (
            saved.get("measured_worker_seconds") if isinstance(saved, dict) else None
        )
        if not (
            isinstance(seconds, (int, float))
            and not isinstance(seconds, bool)
            and isinstance(links, list)
            and links
        ):
            problems.append(
                f"{label}: time_saved must hold measured_worker_seconds (a number) and run_links (a non-empty list)"
            )
        if action == "move":
            destination = row.get("destination")
            if not (
                isinstance(destination, dict)
                and destination.get("lane")
                and destination.get("trigger") in LATER_TRIGGERS
            ):
                problems.append(
                    f"{label}: destination of a move must name a lane and a later trigger "
                    f"({'|'.join(LATER_TRIGGERS)})"
                )
    return problems


def _cell(value: object) -> str:
    if isinstance(value, dict):
        text = ", ".join(f"{k}: {_cell(v)}" for k, v in value.items())
    elif isinstance(value, list):
        text = ", ".join(_cell(v) for v in value)
    else:
        text = "" if value is None else str(value)
    return text.replace("|", "/").replace("\n", " ")


def ledger_markdown(rows: list[dict]) -> str:
    header = [
        "action",
        "ids or files",
        "destination",
        "time saved",
        "protection lost",
        "why ROI too low",
        "still covered by",
        "strategy",
        "approver",
    ]
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    for row in rows:
        ids = row.get("node_ids") or row.get("files") or []
        cells = [
            row.get("action"),
            ids,
            row.get("destination"),
            row.get("time_saved"),
            row.get("protection_lost"),
            row.get("why_roi_too_low"),
            row.get("still_covered_by"),
            row.get("strategy"),
            row.get("approver"),
        ]
        lines.append("| " + " | ".join(_cell(c) for c in cells) + " |")
    return "\n".join(lines)


def _cmd_ledger(args: argparse.Namespace) -> int:
    rows = load_ledger(args.file)
    if args.markdown:
        print(ledger_markdown(rows))
        return EXIT_OK
    problems = validate_rows(rows)
    if args.json:
        print(json.dumps({"rows": len(rows), "problems": problems}, indent=1))
    else:
        for problem in problems:
            print(problem)
        if not problems:
            print(f"ledger ok: {len(rows)} row(s)")
    return EXIT_FAILED if problems else EXIT_OK


# ----- partition and timings -----
TIMINGS_PATH = REPO_ROOT / "tests" / "ci_support" / "timings.json"
TIMINGS_SCHEMA = "ci-timings/1"
DEFAULT_SECONDS = 1.0
SLOW_ITEM_SECONDS = 1.0
SLOW_FILE_SECONDS = 60.0  # the summary check warns about an unrecorded file above this
PHASES = ("setup", "call", "teardown")


def load_timings(path: str | Path | None = None) -> dict:
    source = Path(path) if path is not None else TIMINGS_PATH
    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise InputError(f"cannot read the timing record {source}: {exc}") from exc
    if not isinstance(data, dict) or not isinstance(data.get("files", {}), dict):
        raise InputError(f"{source}: not a {TIMINGS_SCHEMA} timing record")
    return data


def moved_files(rows: list[dict]) -> set[str]:
    """Whole files that a ledger ``move`` row sends to a later-trigger lane."""
    moved: set[str] = set()
    for row in rows:
        destination = row.get("destination")
        if (
            row.get("action") == "move"
            and isinstance(destination, dict)
            and destination.get("trigger") in LATER_TRIGGERS
        ):
            moved.update(row.get("files") or [])
    return moved


def file_seconds(files: list[str], timings: dict) -> dict[str, float]:
    """Seconds per file; a file with no timing gets the mean of the recorded inventory files, else 1.0."""
    recorded = {
        path: float(entry["seconds"])
        for path, entry in timings.get("files", {}).items()
        if path in set(files) and isinstance(entry, dict) and "seconds" in entry
    }
    default = sum(recorded.values()) / len(recorded) if recorded else DEFAULT_SECONDS
    return {path: recorded.get(path, default) for path in files}


def partition(
    files: list[str], seconds: dict[str, float], shards: int
) -> tuple[list[list[str]], list[float]]:
    """Greedy longest-first assignment of whole files; ties by path, shard count capped at the file count.

    Among shards with the same total the one with fewer files wins, so zero-cost files still fill every shard."""
    if shards < 1:
        raise InputError("--shards must be at least 1")
    if not files:
        raise InputError("the inventory is empty: there is nothing to partition")
    count = min(shards, len(files))
    bins: list[list[str]] = [[] for _ in range(count)]
    totals = [0.0] * count
    for path in sorted(files, key=lambda p: (-seconds[p], p)):
        index = min(range(count), key=lambda j: (totals[j], len(bins[j]), j))
        bins[index].append(path)
        totals[index] += seconds[path]
    return [sorted(b) for b in bins], totals


def shard_bins(
    files: list[str], rows: list[dict], timings: dict, count: int
) -> tuple[list[list[str]], list[float]]:
    """The one function that decides which files a shard holds: the ordered bins and their totals.

    Files that a ledger ``move`` row sends to a later lane are removed first; the rest are weighed with
    ``file_seconds`` and assigned by ``partition`` (the count is capped at the file count)."""
    moved = moved_files(rows)
    kept = [path for path in files if path not in moved]
    return partition(kept, file_seconds(kept, timings), count)


def _shard_index(lane: dict) -> int | None:
    index = (lane.get("selection") or {}).get("shard")
    return index if isinstance(index, int) and not isinstance(index, bool) else None


def shard_assignment(
    table: dict, files: list[str], rows: list[dict], timings: dict
) -> dict[str, set[str]]:
    """One entry for every shard lane of ``table``: ``shard-i`` maps to bin ``i`` as a set.

    No shard lane gives an empty mapping. A lane whose index is at or above the capped bin count, and every
    lane when no file is left after the moves (``shard_bins`` raises on an empty input) or when ``shards`` is
    not a positive integer (``check_plan`` reports that), gets an empty set, so a lookup never raises."""
    names = {
        lane["name"]: _shard_index(lane)
        for lane in table["lanes"]
        if _shard_index(lane) is not None
    }
    if not names:
        return {}
    count = table.get("shards")
    moved = moved_files(rows)
    left = [path for path in files if path not in moved]
    if not left or not isinstance(count, int) or isinstance(count, bool) or count < 1:
        return {name: set() for name in names}
    bins, _ = shard_bins(files, rows, timings, count)
    return {
        name: set(bins[index]) if index < len(bins) else set()
        for name, index in names.items()
    }


def assignment_hash(bins: list[list[str]]) -> str:
    return hashlib.sha256(
        json.dumps({"shards": len(bins), "assignment": bins}, sort_keys=True).encode()
    ).hexdigest()


def _cmd_partition(args: argparse.Namespace) -> int:
    count = args.shards
    if count is None:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                count = lanes.load_lanes(args.lanes).get("shards")
        except (OSError, ValueError) as exc:
            raise InputError(f"cannot read the lane table: {exc}") from exc
        if count is None:
            raise InputError(
                "partition needs --shards, or a `shards` value in the lane table"
            )
        if not isinstance(count, int) or isinstance(count, bool):
            raise InputError(
                f"the `shards` of the lane table is not an integer: {count!r}"
            )
    files, notes = inventory(REPO_ROOT, args.lanes)
    bins, totals = shard_bins(
        files, load_ledger(args.ledger), load_timings(args.timings), count
    )
    if args.index is not None:
        if args.index < 0 or args.index >= len(bins):
            raise InputError(
                f"--index {args.index} is outside 0..{len(bins) - 1} (the shard count is capped at {len(bins)})"
            )
        if args.json:
            print(
                json.dumps({"index": args.index, "files": bins[args.index]}, indent=1)
            )
        else:
            for path in bins[args.index]:
                print(path)
        return EXIT_OK
    digest = assignment_hash(bins)
    if args.json:
        print(
            json.dumps(
                {
                    "hash": digest,
                    "shards": len(bins),
                    "requested": count,
                    "totals": [round(t, 3) for t in totals],
                    "files": [len(b) for b in bins],
                },
                indent=1,
            )
        )
        return EXIT_OK
    print(f"assignment-hash: {digest}")
    capped = f" (capped from {count})" if len(bins) != count else ""
    print(f"shards: {len(bins)}{capped}")
    for index, (members, total) in enumerate(zip(bins, totals, strict=True)):
        print(f"shard {index}: {len(members)} files, {total:.1f} seconds")
    return EXIT_OK


def _total(phases: tuple[float, float, float]) -> float:
    # Plain "+": sum() rounds differently from Python 3.12 on, which would move the slow-item boundary.
    setup, call, teardown = phases
    return setup + call + teardown


def _median(values: list[float]) -> float:
    # Halved first: adding the two middle values of an even count can overflow to inf.
    return 2 * statistics.median([value / 2 for value in values])


def _timing_entries(path: Path) -> dict[str, tuple[float, float, float]]:
    """(setup, call, teardown) seconds per test id of one timing file; any bad content raises."""
    body = json.loads(path.read_text(encoding="utf-8"))
    entries: dict[str, tuple[float, float, float]] = {}
    for nodeid, entry in body.get("items", {}).items():
        values = [entry[k] for k in PHASES]
        if not all(type(x) in (int, float) for x in values):  # bool is refused
            raise ValueError(f"non-numeric seconds for {nodeid}")
        phases = tuple(float(x) for x in values)
        if not (all(x >= 0 for x in phases) and math.isfinite(_total(phases))):
            raise ValueError(f"negative or non-finite seconds for {nodeid}")
        entries[nodeid] = phases
    return entries


def run_item_times(folder: str | Path) -> dict[str, tuple[float, float, float]]:
    """(setup, call, teardown) seconds of every test of one run.

    ``folder`` holds ``timing-*.json`` files, or one sub-folder per lane artifact that does. An id in two files
    of one folder is refused; an id that two lanes ran counts once, with its larger total."""
    root = Path(folder)
    paths = sorted([*root.glob("timing-*.json"), *root.glob("*/timing-*.json")])
    if not paths:
        raise InputError(f"no timing-*.json file in {folder}")
    times: dict[str, tuple[float, float, float]] = {}
    seen: dict[tuple[Path, str], str] = {}
    for path in paths:
        try:
            entries = _timing_entries(path)
        except (
            Exception
        ) as exc:  # whatever a bad file provokes is an input error, never a traceback
            raise InputError(
                f"cannot read {path}: {type(exc).__name__}: {exc}"
            ) from exc
        for nodeid, phases in entries.items():
            if (path.parent, nodeid) in seen:
                raise InputError(
                    f"{nodeid} has timing entries in both {seen[path.parent, nodeid]} and {path.name}"
                )
            seen[path.parent, nodeid] = path.name
            if nodeid not in times or _total(phases) > _total(times[nodeid]):
                times[nodeid] = phases
    return times


def build_timings(
    folders: str | Path | list[str],
    source_run: str | None = None,
    commit: str | None = None,
) -> dict:
    """The ``ci-timings/1`` record built from one folder of timing files per run.

    Each test gets the median of its per-run totals, over the runs that have it."""
    if isinstance(folders, (str, Path)):
        folders = [folders]
    runs = [run_item_times(folder) for folder in folders]
    files: dict[str, dict] = {}
    slow: dict[str, dict] = {}
    for nodeid in dict.fromkeys(nodeid for run in runs for nodeid in run):
        readings = [run[nodeid] for run in runs if nodeid in run]
        total = _median([_total(phases) for phases in readings])
        file_entry = files.setdefault(
            nodeid.split("::", 1)[0], {"seconds": 0.0, "items": 0}
        )
        file_entry["seconds"] += total
        file_entry["items"] += 1
        if total >= SLOW_ITEM_SECONDS:
            slow[nodeid] = {
                k: round(_median(seconds), 3)
                for k, seconds in zip(PHASES, zip(*readings, strict=True), strict=True)
            }
    for path, entry in files.items():
        if not math.isfinite(entry["seconds"]):
            raise InputError(f"the seconds of {path} are too large to record")
        entry["seconds"] = round(entry["seconds"], 3)
    if commit is None:
        first = Path(folders[0])
        for record in [first / "record.json", *sorted(first.glob("*/record.json"))]:
            if not record.is_file():
                continue
            try:
                commit = json.loads(record.read_text(encoding="utf-8")).get("commit")
            except Exception as exc:  # a bad file is an input error, never a traceback
                raise InputError(
                    f"cannot read {record}: {type(exc).__name__}: {exc}"
                ) from exc
            break
    return {
        "schema": TIMINGS_SCHEMA,
        "source_run": source_run,
        "commit": commit,
        "files": dict(sorted(files.items())),
        "slow_items": dict(sorted(slow.items())),
    }


def _cmd_timings(args: argparse.Namespace) -> int:
    body = build_timings(args.source, args.source_run, args.commit)
    out = Path(args.out) if args.out else TIMINGS_PATH
    out.write_text(json.dumps(body, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    runs = len(args.source)
    print(
        f"wrote {out}: {len(body['files'])} files, {len(body['slow_items'])} slow items, "
        f"from {runs} run{'' if runs == 1 else 's'}"
    )
    return EXIT_OK


# ----- check -----
MAX_LISTED = 20


def eval_marker_expression(expression: str, names) -> bool:
    """Evaluate a pytest ``-m`` style expression (``and``, ``or``, ``not``, parentheses) over marker names."""
    tokens = re.findall(r"\(|\)|[^\s()]+", expression)
    present = set(names)
    pos = 0

    def peek() -> str | None:
        return tokens[pos] if pos < len(tokens) else None

    def take() -> str | None:
        nonlocal pos
        token = peek()
        pos += 1
        return token

    def parse_or() -> bool:
        value = parse_and()
        while peek() == "or":
            take()
            rhs = parse_and()
            value = value or rhs
        return value

    def parse_and() -> bool:
        value = parse_not()
        while peek() == "and":
            take()
            rhs = parse_not()
            value = value and rhs
        return value

    def parse_not() -> bool:
        if peek() == "not":
            take()
            return not parse_not()
        return parse_atom()

    def parse_atom() -> bool:
        token = take()
        if token == "(":
            value = parse_or()
            if take() != ")":
                raise ValueError(
                    f"unbalanced parenthesis in marker expression {expression!r}"
                )
            return value
        if token in (None, ")", "and", "or", "not"):
            raise ValueError(f"cannot read marker expression {expression!r}")
        return token in present

    result = parse_or()
    if pos != len(tokens):
        raise ValueError(f"cannot read marker expression {expression!r}")
    return result


def _selection(lane: dict) -> dict:
    return lane.get("selection") or {}


def _is_shard_lane(lane: dict) -> bool:
    return _shard_index(lane) is not None


def _is_path_lane(lane: dict) -> bool:
    return _is_shard_lane(lane) or (
        bool(_selection(lane).get("paths"))
        and not _selection(lane).get("marker_expression")
    )


def _covers(paths: list[str], file: str) -> bool:
    return any(file == p or file.startswith(p.rstrip("/") + "/") for p in paths)


def lane_files(
    lane: dict,
    files: list[str],
    serial: set[str],
    assignment: dict[str, set[str]] | None = None,
) -> set[str]:
    """Test files a lane plans: the files under its paths; a serial-only file only when the lane names it.

    A shard lane plans the set ``assignment[<lane name>]`` that ``shard_assignment`` made; without an
    assignment it raises ``ValueError``."""
    if _is_shard_lane(lane):
        if assignment is None:
            raise ValueError(
                f"lane {lane['name']!r} is a shard lane: its files come from shard_assignment"
            )
        return set(assignment[lane["name"]])
    paths = _selection(lane).get("paths") or []
    chosen = {f for f in files if f not in serial and _covers(paths, f)}
    return chosen | {p for p in paths if p in serial}


def row_covers(row: dict, nodeid: str) -> bool:
    """True when the ledger row names the node id, or names its file in ``files``."""
    return nodeid in (row.get("node_ids") or []) or nodeid.split("::", 1)[0] in (
        row.get("files") or []
    )


def row_covers_file(row: dict, path: str) -> bool:
    return path in (row.get("files") or []) or any(
        n.startswith(path + "::") for n in (row.get("node_ids") or [])
    )


def approves(row: object) -> bool:
    """True for a row that approves a loss: a known action other than ``keep``. A malformed row (no
    action, an unknown one, not a mapping) approves nothing, whatever else it names."""
    return (
        isinstance(row, dict)
        and row.get("action") in ACTIONS
        and row.get("action") != "keep"
    )


def _listed(items: list[str]) -> str:
    shown = ", ".join(items[:MAX_LISTED])
    return shown + (
        f" ... and {len(items) - MAX_LISTED} more" if len(items) > MAX_LISTED else ""
    )


def check_plan(
    table: dict, rows: list[dict], files: list[str], timings: dict | None = None
) -> list[str]:
    """Plan phase: every file is in exactly one path-selected lane; the shard count fits the files.

    ``timings`` weighs the files of the shard lanes (default: an empty record, every file weighs the same)."""
    problems: list[str] = []
    serial = {e["path"] for e in table["exclusions"] if e["kind"] == "serial-only"}
    assignment = shard_assignment(table, files, rows, timings or {})
    path_lanes = [lane for lane in table["lanes"] if _is_path_lane(lane)]
    planned = {
        lane["name"]: lane_files(lane, files, serial, assignment) for lane in path_lanes
    }
    for path in sorted(set(files) | serial):
        owners = [name for name, members in planned.items() if path in members]
        if not owners:
            # Only a row that names the whole file accounts for its removal: the plan phase does not know
            # the ids of a file, so a row for one id must not excuse the others.
            if not any(
                approves(row) and path in (row.get("files") or []) for row in rows
            ):
                problems.append(
                    f"{path}: the test file is in no lane and no ledger row accounts for its removal"
                )
        elif len(owners) > 1 and not any(row_covers_file(row, path) for row in rows):
            problems.append(
                f"{path}: the test file is in lanes {', '.join(owners)} and no ledger row accounts for the overlap at node level"
            )
    shards = table.get("shards")
    if shards is not None:
        if not isinstance(shards, int) or isinstance(shards, bool) or shards < 1:
            problems.append(f"shards: {shards!r} is not a positive integer")
        else:
            left = len(files) - len(moved_files(rows) & set(files))
            if shards > left:
                problems.append(
                    f"shards: the shard count {shards} exceeds the file count {left}"
                )
        if not files:
            problems.append("the expected shard list is empty")
    empty = [name for name, members in assignment.items() if not members]
    if empty:
        problems.append(f"shard lanes with no test file: {_listed(empty)}")
    return problems


def _repo_relative(path: str, root: Path = REPO_ROOT) -> str:
    candidate = Path(path)
    if candidate.is_absolute():
        try:
            return candidate.relative_to(root).as_posix()
        except ValueError:
            return candidate.as_posix()
    return candidate.as_posix().removeprefix("./")


def check_job(
    record: dict,
    lane_name: str,
    table: dict,
    rows: list[dict],
    files: list[str],
    timings: dict | None = None,
) -> list[str]:
    """Job phase: what one lane collected and deselected against its plan, the lane table and the ledger.

    ``timings`` weighs the files of the shard lanes (default: an empty record, every file weighs the same)."""
    lane = next((entry for entry in table["lanes"] if entry["name"] == lane_name), None)
    if lane is None:
        raise InputError(f"no lane named {lane_name!r} in the lane table")
    problems: list[str] = []
    serial = {e["path"] for e in table["exclusions"] if e["kind"] == "serial-only"}
    assignment = shard_assignment(table, files, rows, timings or {})
    planned = lane_files(lane, files, serial, assignment)
    collected_files = {
        nodeid.split("::", 1)[0] for nodeid in record.get("collected", [])
    }
    skipped = set(record.get("skipped_files", []))
    outside = sorted(collected_files - planned)
    if outside:
        problems.append(
            f"collected ids differ from the planned files: files outside the plan of lane {lane_name}: {_listed(outside)}"
        )
    expression = _selection(lane).get("marker_expression")
    args = record.get("args") or {}
    option_removed = list(args.get("deselect") or [])
    uses_keyword = bool(args.get("keyword"))
    unexplained = []
    explained_by_file: dict[str, list[bool]] = {}
    for item in record.get("deselected", []):
        nodeid, markers = item["id"], item.get("markers", [])
        # An id removed by `-k` or `--deselect` is never accounted for by a marker expression. The record
        # cannot say which of `-k` and `-m` removed an id, so a run that uses `-k` accounts for none.
        by_marker = (
            expression is not None
            and not uses_keyword
            and not any(nodeid.startswith(prefix) for prefix in option_removed)
            and not eval_marker_expression(expression, markers)
        )
        explained = by_marker or any(
            approves(row) and row_covers(row, nodeid) for row in rows
        )
        explained_by_file.setdefault(nodeid.split("::", 1)[0], []).append(explained)
        if not explained:
            unexplained.append(nodeid)
    if _is_path_lane(lane):
        # A file with no collected id is no omission when the ledger approves its removal: either a non-keep
        # row names the whole file, or every id of it that was deselected has a non-keep row. A row that names
        # one id never excuses the rest of the file (an unexplained deselection is also reported below).
        approved_away = {f for f, flags in explained_by_file.items() if all(flags)}
        approved_away |= {
            f
            for f in planned - collected_files
            if any(approves(row) and f in (row.get("files") or []) for row in rows)
        }
        missing = sorted(planned - collected_files - skipped - approved_away)
        if missing:
            problems.append(
                f"collected ids differ from the planned files: planned files with no collected id of lane {lane_name}: {_listed(missing)}"
            )
    if unexplained:
        why = (
            "no marker expression"
            if expression is None
            else f"not accounted for by the marker expression {expression!r}"
        )
        problems.append(
            f"deselected ids with {why} and no ledger row in lane {lane_name}: {_listed(unexplained)}"
        )
    known = {e["path"] for e in table["exclusions"]}
    for ignored in args.get("ignore") or []:
        if _repo_relative(ignored) not in known:
            problems.append(f"new ignore {ignored!r} is not in the exclusion source")
    for pattern in args.get("ignore_glob") or []:
        problems.append(f"new ignore-glob {pattern!r} is not in the exclusion source")
    return problems


def _load_json(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise InputError(f"cannot read {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise InputError(f"{path}: not a JSON object")
    return data


def check_summary(
    records_dir: Path,
    table: dict,
    rows: list[dict],
    commit: str,
    run_id: str,
    attempt: str,
    event: str,
    needs: dict,
) -> tuple[list[str], list[str]]:
    """Summary phase over the records of every per-push lane that runs on ``event``; returns (problems, notes)."""
    problems: list[str] = []
    notes: list[str] = []
    expected = [
        lane
        for lane in table["lanes"]
        if lane["trigger"] == "per-push" and event in lane["runs_on_event"]
    ]
    if not expected:
        problems.append(
            f"no per-push lane of the lane table runs on the event {event!r}"
        )
    loaded: dict[str, dict] = {}
    for lane in expected:
        path = records_dir / lane["artifact"] / "record.json"
        if not path.is_file():
            problems.append(
                f"lane {lane['name']}: the current-run record {lane['artifact']}/record.json is missing"
            )
            continue
        record = _load_json(path)
        absent = [
            key
            for key in ("commit", "run_id", "run_attempt", "collected")
            if record.get(key) in (None, "")
        ]
        if absent:
            problems.append(
                f"lane {lane['name']}: the record is incomplete (no {', '.join(absent)})"
            )
            continue
        if record["commit"] != commit or str(record["run_id"]) != run_id:
            problems.append(
                f"lane {lane['name']}: the record belongs to another run or commit (commit {record['commit']}, run {record['run_id']})"
            )
            continue
        if record.get("lane") not in (None, lane["name"]):
            problems.append(
                f"lane {lane['name']}: the record says it was written by lane {record['lane']}"
            )
            continue
        recorded = str(record["run_attempt"])
        notes.append(f"record {lane['name']}: attempt {recorded}")
        if recorded != attempt:
            result = (needs.get(record.get("job") or "") or {}).get("result")
            if not (
                recorded.isdigit()
                and attempt.isdigit()
                and int(recorded) < int(attempt)
                and result == "success"
            ):
                problems.append(
                    f"lane {lane['name']}: the record is from attempt {recorded}, not {attempt}, and its job {record.get('job')!r} result is {result!r}"
                )
                continue
        loaded[lane["name"]] = record
    owners: dict[str, list[str]] = {}
    for name, record in loaded.items():
        for nodeid in record["collected"]:
            owners.setdefault(nodeid, []).append(name)
    duplicated = sorted(
        nodeid
        for nodeid, names in owners.items()
        if len(names) > 1 and not any(row_covers(row, nodeid) for row in rows)
    )
    if duplicated:
        problems.append(
            f"ids collected by two per-push lanes without a ledger row: {_listed(duplicated)}"
        )
    by_name = {lane["name"]: lane for lane in table["lanes"]}
    groups: dict[str, list[str]] = {}
    for lane in table["lanes"]:
        if lane.get("group"):
            groups.setdefault(lane["group"], []).append(lane["name"])
    for index, row in enumerate(rows, start=1):
        action, destination = row.get("action"), row.get("destination")
        label = f"ledger row {index}"
        if action == "keep":
            lane_names = (
                [destination]
                if isinstance(destination, str)
                else list(destination or [])
            )
            for lane_name in lane_names:
                # A destination names one lane, or a lane group: the union of the records of the group's
                # lanes that were loaded must hold the id (a group with no loaded record is skipped).
                if lane_name in loaded:
                    sources, what = [lane_name], f"lane {lane_name}"
                else:
                    sources = [n for n in groups.get(lane_name, []) if n in loaded]
                    what = f"lane group {lane_name}"
                if not sources:
                    continue
                have = {n for source in sources for n in loaded[source]["collected"]}
                missing = [n for n in row.get("node_ids") or [] if n not in have]
                missing += [
                    f
                    for f in row.get("files") or []
                    if not any(n.startswith(f + "::") for n in have)
                ]
                if missing:
                    problems.append(
                        f"{label}: destination {what} runs on {event} and did not collect {_listed(missing)}"
                    )
        elif action == "move" and isinstance(destination, dict):
            target = by_name.get(destination.get("lane"))
            if target is None:
                problems.append(
                    f"{label}: destination lane {destination.get('lane')!r} is not in the lane table"
                )
            elif target["trigger"] in LATER_TRIGGERS:
                approved = target.get("approved_assignment") or []
                not_approved = [
                    x
                    for x in [*(row.get("node_ids") or []), *(row.get("files") or [])]
                    if x not in approved and x.split("::", 1)[0] not in approved
                ]
                if not_approved:
                    problems.append(
                        f"{label}: the later-trigger destination {target['name']} differs from its approved assignment: {_listed(not_approved)}"
                    )
    return problems, notes


# A node id: path.py::name, with an optional [parameter] that may hold any text. The path may hold spaces
# (not as its first character) but no "::", so it never runs from one id of a rename line into the other.
_NODE_ID = r"(?!\s)(?:(?!::)[^\[\]])+\.py::[^\s\[\]]+(?:\[.*\])?"
RENAME_LINE = re.compile(rf"({_NODE_ID}) -> ({_NODE_ID})")


def _rename(entry: str) -> tuple[str, str] | None:
    """The (old id, new id) of an ``old-id -> new-id`` entry, or None for any other entry.

    Both sides must be full node ids. Brackets inside a parameter are not counted, because a parameter can hold
    a lone one. An entry whose parameter holds ``] -> path.py::name[`` has the same text as a rename line: it is
    read as one, split at the last place that fits."""
    match = RENAME_LINE.fullmatch(entry)
    return (match[1], match[2]) if match else None


def load_expected(path: str | Path) -> dict[str, str]:
    """The expected-differences file: one entry per line (a whole test file path, a full node id, or
    ``old-id -> new-id`` for a renamed test), an optional reason after the first tab; blank lines and lines that
    start with ``#`` are skipped. Returns entry -> reason. Two rename lines with one old id or one new id are
    unreadable input."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise InputError(
            f"cannot read the expected-differences file {path}: {exc}"
        ) from exc
    entries: dict[str, str] = {}
    # collected per line: ``entries`` holds a repeated rename line only once
    renames: list[tuple[str, str]] = []
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        entry, _, reason = line.partition("\t")
        entry = entry.strip()
        entries[entry] = reason.strip()
        if pair := _rename(entry):
            renames.append(pair)
    for side, ids in zip(("old", "new"), zip(*renames)):
        twice = sorted({i for i in ids if ids.count(i) > 1})
        if twice:
            raise InputError(
                f"{path}: more than one rename line has the {side} id {_listed(twice)}"
            )
    return entries


def _merge_group_outcomes(
    recorder, folders: list[tuple[str, Path]]
) -> tuple[dict[str, str], list[str]]:
    """The outcomes of every folder of a lane group merged; the ids found in two folders (never merged twice)."""
    merged: dict[str, str] = {}
    origin: dict[str, str] = {}
    twice: list[str] = []
    for name, folder in folders:
        try:
            outcomes = recorder.merged_outcomes(folder)
        except (OSError, ValueError, KeyError) as exc:
            raise InputError(f"cannot read the records of lane {name}: {exc}") from exc
        for nodeid, outcome in outcomes.items():
            if nodeid in merged:
                twice.append(f"{nodeid} (in {origin[nodeid]} and {name})")
                continue
            merged[nodeid] = outcome
            origin[nodeid] = name
    return merged, sorted(twice)


def _extra_group_records(
    members: list[dict], base_dirs: list[Path], candidate_dir: Path
) -> list[str]:
    """Record folders that look like the group's lane artifacts (same name with another number) but are
    not named by any lane of the table, in the given baseline folders and in the candidate folder."""
    named = {m["artifact"] for m in members}
    prefixes = {re.sub(r"\d+$", "", artifact) for artifact in named}
    if len(prefixes) != 1 or "" in prefixes or prefixes == named:
        return []
    pattern = re.compile(rf"^{re.escape(prefixes.pop())}\d+$")
    found: list[str] = []
    for root in (*base_dirs, candidate_dir):
        if not root.is_dir():
            continue
        found += [
            f"{root.name}/{folder.name}"
            for folder in sorted(root.iterdir())
            if folder.is_dir()
            and pattern.match(folder.name)
            and folder.name not in named
        ]
    return found


def check_compare(
    baseline_dir: Path,
    candidate_dir: Path,
    table: dict,
    rows: list[dict],
    expected: dict[str, str] | None = None,
) -> tuple[list[str], list[str]]:
    """Compare the collected tests and outcomes of a candidate with a baseline; returns (problems, notes).

    The lanes that share a ``group`` form one entry named after the group: its candidate side merges the
    records of every lane artifact of the group, its baseline side is the folder ``ci-record-<group>`` when it
    exists and the merged lane artifacts otherwise. A lane without a group is compared as one entry. Every
    difference needs a non-keep ledger row, except a one-sided difference of an ``expected`` entry (a whole file
    path or a full node id), which is returned as a note; a changed outcome is never expected.

    An ``old-id -> new-id`` entry states a rename: when the old id is only in the baseline and the new id only
    in the candidate of one entry, their outcomes are compared; an equal outcome is a note, a different one needs
    a ledger row. Two things neither ``expected`` nor the ledger accepts: an id only in the candidate (or a
    renamed one with a changed outcome) that did not pass, except the new id of a rename line whose result is
    unchanged, and an ``expected`` entry whose file (of a rename, the new id's file) a candidate record lists
    as skipped as a whole, which leaves its tests without ids."""
    from tests.ci_support import record as recorder

    expected = expected or {}
    problems: list[str] = []
    notes: list[str] = []
    used: set[str] = set()
    skipped_files: set[str] = set()
    units: dict[str, list[dict]] = {}
    for lane in table["lanes"]:
        units.setdefault(lane.get("group") or lane["name"], []).append(lane)
    for unit, members in units.items():
        grouped = any(lane.get("group") for lane in members)
        label = f"lane group {unit}" if grouped else f"lane {unit}"
        cand_folders = [(m["name"], candidate_dir / m["artifact"]) for m in members]
        single = baseline_dir / f"ci-record-{unit}"
        single_baseline = grouped and (single / "record.json").is_file()
        if single_baseline:
            base_folders = [(unit, single)]
        else:
            base_folders = [(m["name"], baseline_dir / m["artifact"]) for m in members]
        # a record folder of the group that the table does not name (an eight-shard baseline against a
        # seven-shard table) would be ignored and its tests could vanish unnoticed
        extra = (
            _extra_group_records(
                members, [] if single_baseline else [baseline_dir], candidate_dir
            )
            if grouped
            else []
        )
        if extra:
            problems.append(
                f"{label}: record folders that the lane table does not name (a different shard count?): {_listed(extra)}"
            )
            continue
        absent = [
            f"{folder.name}/record.json"
            for _, folder in (*base_folders, *cand_folders)
            if not (folder / "record.json").is_file()
        ]
        if absent:
            where = "the baseline or the candidate folder"
            problems.append(
                f"{label}: record.json is missing in {where}: {_listed(absent)}"
                if grouped
                else f"{label}: record.json is missing in {where}"
            )
            continue
        for _, folder in cand_folders:
            skipped_files.update(
                _load_json(folder / "record.json").get("skipped_files", [])
            )
        before, doubled_before = _merge_group_outcomes(recorder, base_folders)
        after, doubled_after = _merge_group_outcomes(recorder, cand_folders)
        if doubled_before or doubled_after:
            problems.append(
                f"{label}: ids with an outcome in two lane records: {_listed(doubled_before + doubled_after)}"
            )
            continue
        not_run = sorted(i for i, o in before.items() if o == recorder.NOT_RUN)
        if not_run:
            problems.append(
                f"{label}: the baseline holds {len(not_run)} not-run id(s) ({_listed(not_run)}) and is rejected as a comparison input"
            )
            continue
        gone, added = set(before) - set(after), set(after) - set(before)
        # a rename line applies when its old id is only in the baseline and its new id only in the candidate
        paired = {
            entry: pair
            for entry in expected
            if (pair := _rename(entry)) and pair[0] in gone and pair[1] in added
        }
        unexplained, refused = [], []
        for entry, (old, new) in paired.items():
            gone.discard(old)
            added.discard(new)
            used.add(entry)
            if before[old] == after[new]:
                notes.append(
                    f"expected: {entry} ({expected[entry] or 'no reason given'})"
                )
                continue
            change = f"{entry}: {before[old]} became {after[new]}"
            if after[new] != "passed":
                refused.append(change)
            elif not any(
                approves(row) and (row_covers(row, old) or row_covers(row, new))
                for row in rows
            ):
                unexplained.append(change)
        # a new test that did not pass is accepted only through a rename with the same outcome
        failing = sorted(i for i in added if after[i] != "passed")
        refused += [f"{i}: only in the candidate, {after[i]}" for i in failing]
        added.difference_update(failing)
        # (node id, text, one-sided): the id stays whole, because a parameter of an id can itself contain ": "
        differences = [(i, f"{i}: only in the baseline", True) for i in sorted(gone)]
        differences += [(i, f"{i}: only in the candidate", True) for i in sorted(added)]
        differences += [
            (i, f"{i}: {before[i]} became {after[i]}", False)
            for i in sorted(set(before) & set(after))
            if before[i] != after[i]
        ]
        for nodeid, text, one_sided in differences:
            entry = next(
                (e for e in (nodeid, nodeid.split("::", 1)[0]) if e in expected), None
            )
            if one_sided and entry is not None:
                used.add(entry)
                notes.append(
                    f"expected: {nodeid} ({expected[entry] or 'no reason given'})"
                )
            # a keep row says the test still runs in two lanes, so it explains no removed or changed test
            elif not any(approves(row) and row_covers(row, nodeid) for row in rows):
                unexplained.append(text)
        if unexplained:
            problems.append(
                f"{label}: differences with no ledger row: {_listed(unexplained)}"
            )
        if refused:
            problems.append(
                f"{label}: tests that did not pass, which neither the expected file nor a ledger row can accept: {_listed(refused)}"
            )
    for entry in expected:
        renamed = _rename(entry)
        file = (renamed[1] if renamed else entry).split("::", 1)[0]
        if file in skipped_files:
            problems.append(
                f"expected entry {entry}: {file} was skipped as a whole in the candidate, so its tests have no outcome"
            )
    notes.extend(
        f"unused expected entry: {entry}" for entry in expected if entry not in used
    )
    return problems, notes


def _need(args: argparse.Namespace, *names: str) -> None:
    missing = [
        f"--{n.replace('_', '-')}" for n in names if getattr(args, n) in (None, "")
    ]
    if missing:
        raise InputError(f"check --phase {args.phase} needs {', '.join(missing)}")


def _escape(text: str, in_property: bool = False) -> str:
    """Escape text for a GitHub workflow command; test paths come from the pull request under test."""
    # A file name that is not UTF-8 holds lone surrogates, which printing and writing would refuse.
    text = text.encode("utf-8", "backslashreplace").decode("utf-8")
    text = text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    if in_property:
        text = text.replace(":", "%3A").replace(",", "%2C")
    return text


def unrecorded_files(
    times: dict[str, tuple[float, float, float]], timings: dict
) -> list[tuple[str, float]]:
    """(file, seconds) of every file that ran and has no entry with seconds in the timing record, slowest first."""
    totals: dict[str, float] = {}
    for nodeid, phases in times.items():
        path = nodeid.split("::", 1)[0]
        totals[path] = totals.get(path, 0.0) + _total(phases)
    missing = []
    for path, total in totals.items():
        entry = timings.get("files", {}).get(path)
        if not (isinstance(entry, dict) and "seconds" in entry):
            # Microseconds: drops float noise and keeps 60.0004 s above 60.
            missing.append((path, round(total, 6)))
    return sorted(missing, key=lambda item: (-item[1], item[0]))


def report_unrecorded(records: Path, timings_path: str | None) -> list[str]:
    """Notes on the test files that ran without a timing entry. Advice only: it never fails the check."""
    try:
        missing = unrecorded_files(run_item_times(records), load_timings(timings_path))
        if not missing:
            return ["every test file that ran is in the timing record"]
        notes = [
            f"test files that ran without an entry in the timing record: {len(missing)}"
        ]
        notes += [f"  {took:.1f} s  {_escape(path)}" for path, took in missing]
        notes += [
            f"::warning file={_escape(path, True)},title=Slow test file is not in the timing record"
            f"::{_escape(path)} took {took:.1f} s and has no entry in tests/ci_support/timings.json; "
            "rebuild the record, see docs/developer-guide/test-suite-and-ci.md"
            for path, took in missing
            if took > SLOW_FILE_SECONDS
        ]
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            rows = [
                f"| {took:.1f} | {_cell(_escape(path))} | "
                f"{f'over {SLOW_FILE_SECONDS:.0f} s' if took > SLOW_FILE_SECONDS else ''} |"
                for path, took in missing
            ]
            with open(summary, "a", encoding="utf-8") as handle:
                handle.write(
                    "### Test files that are not in the timing record\n\n"
                    "| seconds | file | |\n|---|---|---|\n" + "\n".join(rows) + "\n"
                )
        return notes
    except (
        Exception
    ) as exc:  # advice only: nothing here may change the result of the check
        return [f"timing report skipped: {_escape(str(exc))}"]


def _cmd_check(args: argparse.Namespace) -> int:
    started = time.monotonic()
    if args.baseline and args.phase in ("job", "summary"):
        print(f"check {args.phase}: baseline run, recorded and not evaluated")
        print(f"elapsed: {time.monotonic() - started:.2f} s")
        return EXIT_OK
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            table = lanes.load_lanes(args.lanes)
    except (OSError, ValueError) as exc:
        raise InputError(f"cannot read the lane table: {exc}") from exc
    rows = load_ledger(args.ledger)
    pending = sum(
        1
        for row in rows
        if isinstance(row, dict) and row.get("approver") == PENDING_APPROVER
    )
    notes: list[str] = (
        [f"pending: {pending} keep row(s) still wait for their approver"]
        if pending
        else []
    )
    if args.phase == "plan":
        files, _ = inventory(REPO_ROOT, args.lanes)
        problems = check_plan(table, rows, files, load_timings(args.timings))
    elif args.phase == "job":
        _need(args, "record", "lane")
        files, _ = inventory(REPO_ROOT, args.lanes)
        problems = check_job(
            _load_json(Path(args.record)),
            args.lane,
            table,
            rows,
            files,
            load_timings(args.timings),
        )
    elif args.phase == "summary":
        _need(args, "records", "commit", "run_id", "attempt", "event", "needs_json")
        try:
            needs = json.loads(args.needs_json)
        except ValueError as exc:
            raise InputError(f"--needs-json is not JSON: {exc}") from exc
        if not isinstance(needs, dict):
            raise InputError("--needs-json must be a JSON object keyed by job id")
        problems, found = check_summary(
            Path(args.records),
            table,
            rows,
            args.commit,
            str(args.run_id),
            str(args.attempt),
            args.event,
            needs,
        )
        notes.extend(found)
        notes.extend(report_unrecorded(Path(args.records), args.timings))
    else:
        _need(args, "baseline_records", "candidate_records")
        problems, found = check_compare(
            Path(args.baseline_records),
            Path(args.candidate_records),
            table,
            rows,
            load_expected(args.expected) if args.expected else None,
        )
        notes.extend(found)
    # The workflow runs one phase directly, never `ledger --validate`: a malformed row (a missing or unknown
    # action) must fail every phase, whatever else the phase finds.
    problems = [f"ledger: {p}" for p in validate_rows(rows)] + problems
    elapsed = time.monotonic() - started
    if args.json:
        print(
            json.dumps(
                {
                    "phase": args.phase,
                    "problems": problems,
                    "notes": notes,
                    "elapsed_seconds": round(elapsed, 3),
                },
                indent=1,
            )
        )
    else:
        for note in notes:
            print(note)
        for problem in problems:
            print(f"FAIL: {problem}")
        print(f"check {args.phase}: {'FAILED' if problems else 'ok'}")
        print(f"elapsed: {elapsed:.2f} s")
    return EXIT_FAILED if problems else EXIT_OK


CHECK_EPILOG = """\
Phases: plan (every test file is in exactly one lane, the shard count fits), job (one lane's record:
collected ids against its planned files, deselected ids against its marker expression and the ledger,
no ignore outside the exclusion source), summary (every per-push lane's record of this run and commit
exists; ids collected by two lanes and ledger destinations are accounted for), compare (a candidate's
collected tests and outcomes against a baseline's, every difference needing a ledger row; the lanes of one
group are compared as one entry, and --expected FILE lists the files or ids whose one-sided difference is
accepted and printed as a note, and renames as old-id -> new-id, whose outcomes are compared; neither it nor the
ledger accepts a candidate-only test that did not pass (except the new id of a rename line whose result is
unchanged), and a listed file that was skipped as a whole fails).

A deselected id is accounted for only by the lane's marker expression (never when `-k` or `--deselect`
removed it, so a run that uses `-k` accounts for none by marker) or by a non-keep ledger row.

What this does not catch: a test deleted later is invisible unless a baseline record is compared; only
the records of lanes in the lane table are read, never logs or the test sources; a `--deselect` argument
is matched by id prefix, as pytest does.
"""


# ----- lane command -----
def lane_words(
    table: dict, name: str, assignment: dict[str, set[str]] | None = None
) -> list[str] | None:
    """The pytest words of one lane: its paths, ``-m`` for a marker expression, and ``--ignore`` for every serial-only
    file a selected folder holds (as the parallel command of the workflow does). None when the lane selects no path.

    A shard lane gives the sorted files of its shard (``assignment[name]``, from ``shard_assignment``) and an
    ``--ignore`` for every serial-only file."""
    lane = next((entry for entry in table["lanes"] if entry["name"] == name), None)
    if lane is None:
        raise InputError(
            f"no lane named {name!r}; the lanes are {', '.join(entry['name'] for entry in table['lanes'])}"
        )
    serial = [e["path"] for e in table["exclusions"] if e["kind"] == "serial-only"]
    if _is_shard_lane(lane):
        if assignment is None:
            raise ValueError(
                f"lane {name!r} is a shard lane: its files come from shard_assignment"
            )
        members = sorted(assignment[name])
        return [*members, *[f"--ignore={path}" for path in serial]] if members else None
    selection = _selection(lane)
    paths = list(selection.get("paths") or [])
    if not paths:
        return None
    words = list(paths)
    if selection.get("marker_expression"):
        words += ["-m", selection["marker_expression"]]
    return words + [
        f"--ignore={path}"
        for path in serial
        if path not in paths and _covers(paths, path)
    ]


def _cmd_lane(args: argparse.Namespace) -> int:
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            table = lanes.load_lanes(args.lanes)
    except (OSError, ValueError) as exc:
        raise InputError(f"cannot read the lane table: {exc}") from exc
    assignment = None
    lane = next((entry for entry in table["lanes"] if entry["name"] == args.name), None)
    if lane is not None and _is_shard_lane(lane):
        files, _ = inventory(REPO_ROOT, args.lanes)
        assignment = shard_assignment(table, files, load_ledger(), load_timings())
    words = lane_words(table, args.name, assignment)
    if words is None:
        print(
            f"lane {args.name} selects no path; pytest with no path would run the whole suite, so nothing runs",
            file=sys.stderr,
        )
        return EXIT_FAILED
    print(json.dumps(words) if args.json else shlex.join(words))
    return EXIT_OK


# ----- trials -----
TRIALS_DIR = REPO_ROOT / "tests" / "ci_support" / "trials"
REQUIRED_STRATEGIES = tuple(f"S-{number:02d}" for number in range(1, 11))
MANIFEST_NAME = re.compile(r"^(S-\d{2})\.txt$")
PENDING_WORD = re.compile(r"\b(pending|incomplete)\b", re.IGNORECASE)
COLLECT_TIMEOUT = 900


def read_manifest(path: Path) -> tuple[list[str], bool]:
    """The entries of one manifest, one per line with spaces kept, and whether a ``#`` line marks it incomplete."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, ValueError) as exc:
        raise InputError(f"cannot read {path}: {exc}") from exc
    entries: list[str] = []
    incomplete = False
    for line in text.split("\n"):
        line = line.rstrip("\r")
        if not line.strip():
            continue
        if line.lstrip().startswith("#"):
            incomplete = incomplete or bool(PENDING_WORD.search(line))
            continue
        entries.append(line.rstrip("/"))
    return entries, incomplete


def _ancestors(entry: str) -> list[str]:
    """The entry and every wider selection that contains it: its function, class, file and folders."""
    head = entry.split("[", 1)[0]
    found = [entry, head]
    parts = head.split("::")
    found.extend("::".join(parts[:count]) for count in range(len(parts) - 1, 0, -1))
    pieces = parts[0].split("/")
    found.extend("/".join(pieces[:count]) for count in range(len(pieces) - 1, 0, -1))
    return found


def _first_overlap(entries: list[str], wider: set[str]) -> tuple[str, str] | None:
    for entry in entries:
        for ancestor in _ancestors(entry):
            if ancestor in wider:
                return entry, ancestor
    return None


def check_trials(
    manifests: dict[str, tuple[list[str], bool]],
    required: tuple[str, ...],
    excluded: set[str],
) -> tuple[list[str], list[str]]:
    """Problems (exit 1) and notes for a set of manifests."""
    problems = [
        f"manifest {name}.txt is missing" for name in required if name not in manifests
    ]
    notes: list[str] = []
    for name, (entries, incomplete) in sorted(manifests.items()):
        if not entries:
            problems.append(f"{name}: lists no test")
        if incomplete:
            notes.append(f"{name}: incomplete, its remainder set is still pending")
        hit = sorted(
            {
                ancestor
                for entry in entries
                for ancestor in _ancestors(entry)
                if ancestor in excluded
            }
        )
        if hit:
            problems.append(
                f"{name}: names a path of the exclusion source: {_listed(hit)}"
            )
    names = sorted(manifests)
    sets = {name: set(manifests[name][0]) for name in names}
    for index, first in enumerate(names):
        for second in names[index + 1 :]:
            found = _first_overlap(manifests[first][0], sets[second])
            if found:
                problems.append(
                    f"{first} and {second} overlap: {first} lists {found[0]!r}, covered by {second} entry {found[1]!r}"
                )
                continue
            found = _first_overlap(manifests[second][0], sets[first])
            if found:
                problems.append(
                    f"{first} and {second} overlap: {second} lists {found[0]!r}, covered by {first} entry {found[1]!r}"
                )
    return problems, notes


def _collect(paths: list[str]) -> tuple[int, list[str], list[str]]:
    """Run ``uv run pytest --collect-only -q`` on paths: exit code, the node-id lines, the last output lines."""
    command = ["uv", "run", "pytest", "--collect-only", "-q", *paths]
    try:
        done = subprocess.run(
            command,
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=COLLECT_TIMEOUT,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise InputError(f"cannot run the collection: {exc}") from exc
    ids = [line for line in done.stdout.split("\n") if "::" in line]
    tail = [line for line in (done.stdout + done.stderr).split("\n") if line.strip()][
        -5:
    ]
    return done.returncode, ids, tail


def verify_manifest(name: str, entries: list[str]) -> list[str]:
    """Entries of one manifest that no longer collect; a failed collection is one problem."""
    paths = sorted({entry.split("::", 1)[0] for entry in entries})
    paths = [
        p for p in paths if not any(p != q and p.startswith(q + "/") for q in paths)
    ]
    code, ids, tail = _collect(paths)
    if code not in (0, 5):
        return [
            f"{name}: the collection of {_listed(paths)} exited {code}: {' | '.join(tail)}"
        ]
    have = {ancestor for node in ids for ancestor in _ancestors(node)}
    missing = [entry for entry in entries if entry not in have]
    return (
        [f"{name}: {len(missing)} id(s) no longer collect: {_listed(missing)}"]
        if missing
        else []
    )


def _cmd_trials(args: argparse.Namespace) -> int:
    folder = Path(args.dir) if args.dir else TRIALS_DIR
    if not folder.is_dir():
        raise InputError(f"no trial folder at {folder}")
    manifests = {}
    for path in sorted(folder.iterdir()):
        match = MANIFEST_NAME.match(path.name)
        if match and path.is_file():
            manifests[match.group(1)] = read_manifest(path)
    required = (
        tuple(s.strip() for s in args.strategies.split(",") if s.strip())
        if args.strategies
        else REQUIRED_STRATEGIES
    )
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            excluded = set(lanes.exclusions("ignore-everywhere")) | set(
                lanes.exclusions("serial-only")
            )
    except (OSError, ValueError) as exc:
        raise InputError(f"cannot read the lane table: {exc}") from exc
    problems, notes = check_trials(manifests, required, excluded)
    verified: list[str] = []
    if args.verify:
        for name, (entries, _) in sorted(manifests.items()):
            if entries:
                found = verify_manifest(name, entries)
                problems.extend(found)
                if not found:
                    verified.append(name)
    if args.json:
        listing = {
            name: {"entries": len(entries), "incomplete": incomplete}
            for name, (entries, incomplete) in sorted(manifests.items())
        }
        print(
            json.dumps(
                {
                    "manifests": listing,
                    "problems": problems,
                    "notes": notes,
                    "verified": verified,
                },
                indent=1,
            )
        )
    else:
        print(f"trials: {len(manifests)} manifest(s) in {folder}")
        for name, (entries, incomplete) in sorted(manifests.items()):
            print(
                f"  {name}: {len(entries)} entries{', incomplete' if incomplete else ''}"
            )
        for note in notes:
            print(f"note: {note}")
        for name in verified:
            print(f"verified: every id of {name} collects")
        for problem in problems:
            print(f"FAIL: {problem}")
        print(f"trials: {'FAILED' if problems else 'ok'}")
    return EXIT_FAILED if problems else EXIT_OK


# ----- report -----
TEST_JOB = "Test on Python 3.10"
SUMMARY_JOB = "Test Summary"
SHARD_JOB = re.compile(r"^Test shard \d+ of \d+$")
TARGET_FACTOR = 5
NOT_DEMONSTRATED = "NOT DEMONSTRATED"
MIN_RUNS = 3
RANK_LISTED = 20
READING_TEXT = {"B": "Reading B, one job (J)", "A": "Reading A, the longest shard (L)"}


def _parse_time(value: object, what: str) -> datetime:
    if not isinstance(value, str) or value.startswith("0001-01-01"):
        raise InputError(f"{what}: no usable time ({value!r})")
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise InputError(f"{what}: not a time: {value!r}") from exc


def load_run(path: str | Path) -> dict:
    """One saved ``gh run view <id> --json jobs`` file as the times this report needs, in seconds."""
    data = _load_json(Path(path))
    listed = data.get("jobs")
    if not isinstance(listed, list) or not listed:
        raise InputError(
            f"{path}: no 'jobs' list (save the output of gh run view <id> --json jobs)"
        )
    jobs = []
    for job in listed:
        if not isinstance(job, dict) or not isinstance(job.get("name"), str):
            raise InputError(f"{path}: a job has no name")
        name, conclusion = job["name"], job.get("conclusion")
        if conclusion == "skipped":
            continue
        if conclusion not in (None, "", "success"):
            raise InputError(
                f"{path}: job {name!r} concluded {conclusion!r}; leave this run out and name it in the evidence"
            )
        jobs.append(
            {
                "name": name,
                "start": _parse_time(
                    job.get("startedAt"), f"{path}: job {name!r} startedAt"
                ),
                "end": _parse_time(
                    job.get("completedAt"), f"{path}: job {name!r} completedAt"
                ),
            }
        )
    tests = [job for job in jobs if job["name"] == TEST_JOB]
    if len(tests) != 1:
        raise InputError(
            f"{path}: expected one job named {TEST_JOB!r}, found {len(tests)}"
        )
    shards = [job for job in jobs if SHARD_JOB.match(job["name"])]
    others = [job for job in jobs if job["name"] != SUMMARY_JOB]

    def seconds(job: dict) -> float:
        return (job["end"] - job["start"]).total_seconds()

    return {
        "file": str(path),
        "J": seconds(tests[0]),
        "L": max(seconds(job) for job in shards) if shards else None,
        "shards": len(shards),
        "W": (
            max(job["end"] for job in jobs) - min(job["start"] for job in jobs)
        ).total_seconds(),
        "bounding": max(others, key=lambda job: job["end"])["name"],
    }


def _spread(values: list[float]) -> float:
    return max(values) - min(values)


def _judged(base: list[float], samples: list[float]) -> dict:
    """One number against one fifth of the baseline median.

    The pass rule uses the spread of the candidate runs only; the baseline spread is printed beside it.
    """
    base_median = statistics.median(base)
    judged: dict = {
        "baseline_median": base_median,
        "baseline_spread": _spread(base),
        "target": base_median / TARGET_FACTOR,
    }
    if samples:
        median = statistics.median(samples)
        margin = judged["target"] - median
        spread = _spread(samples)
        word = (
            "PASS"
            if margin >= spread
            else "FAIL"
            if margin <= -spread
            else "BORDERLINE"
        )
        judged.update(median=median, margin=margin, spread=spread, verdict=word)
    return judged


def reading_result(
    reading: str, baseline: list[dict], candidate: list[dict], extension: bool = False
) -> dict:
    """The numbers and the verdict of one reading. A run that does not have this reading's shape is not an input to it.

    A reading judges its job time and the total wait W, and passes only when both pass.
    """
    key = "J" if reading == "B" else "L"
    chosen = [run for run in candidate if bool(run["shards"]) == (reading == "A")]
    samples = [run[key] for run in chosen]
    base = [run["J"] for run in baseline]
    result: dict = {
        "reading": reading,
        "baseline_samples": base,
        "candidate_samples": samples,
        "baseline_w": [run["W"] for run in baseline],
        "candidate_w": [run["W"] for run in chosen],
        **_judged(base, samples),
    }
    result["w"] = _judged(result["baseline_w"], result["candidate_w"])
    bounding = sorted({run["bounding"] for run in chosen})
    counts = {
        name: sum(1 for run in chosen if run["bounding"] == name) for name in bounding
    }
    result["bounding"] = (
        max(sorted(counts), key=lambda name: counts[name]) if counts else None
    )
    result["bounding_runs"] = counts.get(result["bounding"], 0) if counts else 0
    rule = f"the three-run rule needs at least {MIN_RUNS} baseline and {MIN_RUNS} candidate runs"
    if not samples:
        result.update(
            verdict=NOT_DEMONSTRATED,
            reason=f"no candidate run has the shape of this reading; {rule}",
        )
        return result
    result["ratio"] = (
        result["baseline_median"] / result["median"] if result["median"] else None
    )
    result["time_verdict"] = result["verdict"]
    if len(base) < MIN_RUNS or len(samples) < MIN_RUNS:
        result.update(
            verdict=NOT_DEMONSTRATED,
            reason=f"{rule}, got {len(base)} and {len(samples)}",
        )
        return result
    words = {result["time_verdict"], result["w"]["verdict"]}
    word = "FAIL" if "FAIL" in words else "PASS" if words == {"PASS"} else "BORDERLINE"
    if word == "BORDERLINE" and extension:
        word, result["reason"] = (
            NOT_DEMONSTRATED,
            "still borderline after the extension runs",
        )
    result["verdict"] = word
    return result


def _number(profile: dict, key: str, where: str = "profile") -> float:
    value = profile.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
        raise InputError(f"{where}: {key!r} must be a number of at least 0")
    return float(value)


def budget_table(profile: dict, baseline_median: float) -> dict:
    """The FR-018 budget table from measured numbers; every input is the profile's own number."""
    workers = _number(profile, "workers")
    if workers < 1:
        raise InputError("profile: 'workers' must be at least 1")
    total, setup, collection = (
        _number(profile, key)
        for key in ("total_worker_seconds", "setup_seconds", "collection_seconds")
    )
    target = baseline_median / TARGET_FACTOR
    removal = total - workers * (target - setup - collection)
    strategies = profile.get("strategies")
    files = profile.get("files")
    if not isinstance(strategies, dict) or not isinstance(files, dict):
        raise InputError("profile: 'strategies' and 'files' must be mappings")
    ceilings, demonstrated, covered = {}, {}, set()
    for name, entry in sorted(strategies.items()):
        if not isinstance(entry, dict):
            raise InputError(f"profile: strategy {name!r} must be a mapping")
        ceilings[name] = _number(entry, "ceiling", f"profile strategy {name!r}")
        demonstrated[name] = (
            _number(entry, "demonstrated", f"profile strategy {name!r}")
            if "demonstrated" in entry
            else 0.0
        )
        covered.update(entry.get("files") or [])
    remainder = sorted(
        (
            (float(seconds), path)
            for path, seconds in files.items()
            if path not in covered
        ),
        reverse=True,
    )
    ranked, running = [], 0.0
    for seconds, path in remainder:
        running += seconds
        ranked.append(
            {
                "file": path,
                "seconds": seconds,
                "cumulative": running,
                "share_of_removal": running / removal if removal > 0 else None,
            }
        )
    return {
        "workers": workers,
        "total": total,
        "setup": setup,
        "collection": collection,
        "target": target,
        "removal": removal,
        "ceilings": ceilings,
        "ceiling_sum": sum(ceilings.values()),
        "demonstrated": demonstrated,
        "demonstrated_sum": sum(demonstrated.values()),
        "gap": removal - sum(ceilings.values()),
        "remainder": ranked,
    }


def _secs(value: float, places: int = 0) -> str:
    return f"{value:,.{places}f} s"


def _list_secs(values: list[float]) -> str:
    return ", ".join(_secs(v) for v in values) if values else "none"


def _number_lines(
    title: str, judged: dict, samples: list[float], word: str
) -> list[str]:
    lines = [
        f"  {title}: baseline median {_secs(judged['baseline_median'])}, one fifth of it {_secs(judged['target'], 1)}; baseline spread {_secs(judged['baseline_spread'])} (printed, not part of the rule)",
        f"    candidate samples: {_list_secs(samples)}",
    ]
    if "median" in judged:
        lines.append(
            f"    candidate median {_secs(judged['median'], 1)}; margin (one fifth minus candidate) {_secs(judged['margin'], 1)}; candidate spread {_secs(judged['spread'], 1)}{word}"
        )
    return lines


def _reading_lines(result: dict) -> list[str]:
    judged = result["verdict"] != NOT_DEMONSTRATED
    lines = [f"{READING_TEXT[result['reading']]}:"]
    lines += _number_lines(
        "job time" if result["reading"] == "B" else "longest shard",
        result,
        result["candidate_samples"],
        f" ({result['time_verdict']})" if judged else "",
    )
    lines += _number_lines(
        "time until all required results (W)",
        result["w"],
        result["candidate_w"],
        f" ({result['w']['verdict']})" if judged else "",
    )
    if "ratio" in result:
        lines.append(
            f"  ratio baseline/candidate {result['ratio']:.2f} (the target needs 5.00)"
        )
        lines.append(
            f"  bounding job: {result['bounding']} ({result['bounding_runs']} of {len(result['candidate_w'])} run(s))"
        )
    reason = f" ({result['reason']})" if result.get("reason") else ""
    lines.append(f"  verdict: {result['verdict']}{reason}")
    return lines


def _budget_lines(table: dict, baseline_median: float) -> list[str]:
    lines = [
        f"FR-018 budget table (baseline median {_secs(baseline_median)}, one fifth {_secs(table['target'], 1)}; every number is the profile's own, overlapping effects must already be removed there)"
    ]
    lines.append(
        f"  workers {table['workers']:g}; measured worker time {_secs(table['total'])}; setup {_secs(table['setup'])}; collection and worker start {_secs(table['collection'])}"
    )
    lines.append(f"  required removal R = {_secs(table['removal'], 1)} of worker time")
    ceilings = (
        ", ".join(f"{name} {_secs(value)}" for name, value in table["ceilings"].items())
        or "none"
    )
    lines.append(f"  measured ceilings: {ceilings}; sum {_secs(table['ceiling_sum'])}")
    lines.append(
        f"  demonstrated savings (kept apart from ceilings): {_secs(table['demonstrated_sum'])}"
    )
    lines.append(
        f"  gap (R minus the sum of ceilings): {_secs(table['gap'], 1)}{' (positive: the owner is shown this table)' if table['gap'] > 0 else ''}"
    )
    remainder = table["remainder"]
    lines.append(
        f"  remainder files ranked by measured cost (first {min(RANK_LISTED, len(remainder))} of {len(remainder)}):"
    )
    for item in remainder[:RANK_LISTED]:
        share = (
            f"{item['share_of_removal'] * 100:.1f}% of R"
            if item["share_of_removal"] is not None
            else "no removal needed"
        )
        lines.append(
            f"    {item['file']}  {_secs(item['seconds'], 1)}  cumulative {_secs(item['cumulative'], 1)} ({share})"
        )
    return lines


def _cmd_report(args: argparse.Namespace) -> int:
    baseline = [load_run(path) for path in args.baseline]
    for run in baseline:
        if run["shards"]:
            raise InputError(
                f"{run['file']}: a baseline run has shard jobs; the baseline is the unchanged workflow"
            )
    candidate = [load_run(path) for path in args.candidate]
    readings = ("B", "A") if args.reading == "both" else (args.reading,)
    results = [
        reading_result(reading, baseline, candidate, args.extension)
        for reading in readings
    ]
    base_median = results[0]["baseline_median"]
    table = None
    if args.profile:
        profile = _load_json(Path(args.profile))
        table = budget_table(profile, base_median)
    if args.json:
        print(json.dumps({"readings": results, "budget": table}, indent=1))
        return EXIT_OK
    print(f"report: {len(baseline)} baseline run(s), {len(candidate)} candidate run(s)")
    print(
        f"baseline job {TEST_JOB!r}: samples {_list_secs(results[0]['baseline_samples'])}"
    )
    for result in results:
        print("\n".join(_reading_lines(result)))
    print(
        "\n".join(_budget_lines(table, base_median))
        if table
        else "FR-018 budget table: not printed (no --profile given)"
    )
    return EXIT_OK


REPORT_EPILOG = """\
Reads files saved from `gh run view <id> --json jobs` (jobs[].name, startedAt, completedAt, conclusion).
The baseline job is the one named "Test on Python 3.10" of an unchanged run. A candidate run with jobs named
"Test shard N of K" is an input to Reading A only (the longest shard, never the gate job); a candidate run
without shard jobs is an input to Reading B only. A reading with no input prints NOT DEMONSTRATED, never
PASS by substitution. W, the time until all required results, is the latest end of any job that ran minus
the earliest start. A reading judges two numbers, its job time and W, each against one fifth of the baseline
median of that number. A number passes when the margin (one fifth minus the candidate median) is at least the
spread of the candidate runs, fails when the margin is at most minus that spread, and is borderline otherwise;
the baseline spread is printed and is not part of the rule. A reading is PASS only when both numbers pass, FAIL
when either fails, BORDERLINE otherwise (with --extension, which says the inputs already include the extra runs
fixed beforehand, BORDERLINE is reported as NOT DEMONSTRATED). Fewer than 3 baseline or 3 candidate runs is
NOT DEMONSTRATED. Exit code 0 whenever the numbers could be computed (the verdict is in the text), 2 when a
file is unreadable or a run has a failed job.

--profile reads a JSON file: {"workers": N, "total_worker_seconds": x, "setup_seconds": x,
"collection_seconds": x, "strategies": {"S-03": {"ceiling": x, "demonstrated": x, "files": [..]}},
"files": {"tests/a.py": seconds}} and prints the FR-018 table.
"""


# ----- parser and entry point -----
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ci_selection.py",
        description="Selection, completeness and measurement tooling for the Python 3.10 CI job.",
    )
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "--json",
        action="store_true",
        help="print machine-readable JSON instead of text",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_inv = sub.add_parser(
        "inventory",
        parents=[common],
        help="list the test files that should run, sorted",
    )
    p_inv.add_argument(
        "--lanes",
        default=None,
        help="lane table to read (default tests/ci_support/lanes.yaml)",
    )
    p_inv.set_defaults(func=_cmd_inventory)

    p_led = sub.add_parser(
        "ledger",
        parents=[common],
        help="validate the ledger or print it as a markdown table",
    )
    p_led.add_argument(
        "--file",
        default=None,
        help="ledger to read (default tests/ci_support/ledger.yaml)",
    )
    mode = p_led.add_mutually_exclusive_group()
    mode.add_argument(
        "--validate", action="store_true", help="check every row (the default)"
    )
    mode.add_argument(
        "--markdown",
        action="store_true",
        help="print the rows as a table for a pull-request description",
    )
    p_led.set_defaults(func=_cmd_ledger)

    p_part = sub.add_parser(
        "partition",
        parents=[common],
        help="assign whole test files to shards, or print one shard",
    )
    p_part.add_argument(
        "--shards",
        type=int,
        default=None,
        help="requested shard count K (capped at the file count); an explicit count never goes through "
        "the lane table; without it the `shards` of the lane table is used",
    )
    p_part.add_argument(
        "--index",
        type=int,
        default=None,
        help="zero-based shard to print; without it the hash and totals print",
    )
    p_part.add_argument(
        "--timings",
        default=None,
        help="timing record (default tests/ci_support/timings.json)",
    )
    p_part.add_argument(
        "--ledger", default=None, help="ledger (default tests/ci_support/ledger.yaml)"
    )
    p_part.add_argument(
        "--lanes", default=None, help="lane table (default tests/ci_support/lanes.yaml)"
    )
    p_part.set_defaults(func=_cmd_partition)

    p_tim = sub.add_parser(
        "timings",
        parents=[common],
        help="build the timing record from the recorder's timing files",
    )
    p_tim.add_argument(
        "--from",
        dest="source",
        required=True,
        nargs="+",
        action="extend",
        metavar="DIR",
        help="one folder per run, with timing-*.json files or one sub-folder per lane that holds them",
    )
    p_tim.add_argument(
        "--out",
        default=None,
        help="file to write (default tests/ci_support/timings.json)",
    )
    p_tim.add_argument(
        "--source-run",
        default=None,
        help="link of the run, or of the runs, the files came from",
    )
    p_tim.add_argument(
        "--commit",
        default=None,
        help="commit of the runs (default: read from a record.json of the first folder)",
    )
    p_tim.set_defaults(func=_cmd_timings)

    p_chk = sub.add_parser(
        "check",
        parents=[common],
        help="check completeness: plan, job, summary or compare",
        description="Check that every test the plan names was collected and every loss is on the ledger.",
        epilog=CHECK_EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p_chk.add_argument(
        "--phase", required=True, choices=["plan", "job", "summary", "compare"]
    )
    p_chk.add_argument(
        "--record", default=None, help="job: the record.json of this job"
    )
    p_chk.add_argument("--lane", default=None, help="job: the lane this job ran")
    p_chk.add_argument(
        "--records",
        default=None,
        help="summary: folder holding <artifact name>/record.json for every lane",
    )
    p_chk.add_argument("--commit", default=None, help="summary: the commit under test")
    p_chk.add_argument(
        "--run-id", dest="run_id", default=None, help="summary: the run id"
    )
    p_chk.add_argument("--attempt", default=None, help="summary: the run attempt")
    p_chk.add_argument(
        "--event",
        default=None,
        help="summary: the event name (push, pull_request, workflow_dispatch)",
    )
    p_chk.add_argument(
        "--needs-json",
        dest="needs_json",
        default=None,
        help="summary: toJSON(needs) of the workflow",
    )
    p_chk.add_argument(
        "--baseline",
        action="store_true",
        help="job and summary: print that the run was recorded and not evaluated, exit 0",
    )
    p_chk.add_argument(
        "--baseline-records",
        dest="baseline_records",
        default=None,
        help="compare: records folder of the baseline",
    )
    p_chk.add_argument(
        "--candidate-records",
        dest="candidate_records",
        default=None,
        help="compare: records folder of the candidate",
    )
    p_chk.add_argument(
        "--expected",
        default=None,
        help="compare: file of expected differences, one whole test file path, full node id or "
        "old-id -> new-id per line, an optional reason after the first tab; a one-sided difference of an entry "
        "and a rename with an unchanged outcome are notes; a candidate-only id that did not pass (except the new "
        "id of such a rename) and an entry whose file was skipped as a whole fail",
    )
    p_chk.add_argument(
        "--lanes", default=None, help="lane table (default tests/ci_support/lanes.yaml)"
    )
    p_chk.add_argument(
        "--ledger", default=None, help="ledger (default tests/ci_support/ledger.yaml)"
    )
    p_chk.add_argument(
        "--timings",
        default=None,
        help="plan and job: timing record that weighs the files of the shard lanes; summary: the record whose "
        "missing files are reported (default tests/ci_support/timings.json)",
    )
    p_chk.set_defaults(func=_cmd_check)

    p_lane = sub.add_parser(
        "lane",
        parents=[common],
        help="print the pytest words of one lane (paths, -m, --ignore); exit 1 when it selects nothing",
    )
    p_lane.add_argument("--name", required=True, help="lane name from the lane table")
    p_lane.add_argument(
        "--lanes", default=None, help="lane table (default tests/ci_support/lanes.yaml)"
    )
    p_lane.set_defaults(func=_cmd_lane)

    p_tri = sub.add_parser(
        "trials",
        parents=[common],
        help="check the saved trial manifests: complete list, disjoint, still collecting",
    )
    p_tri.add_argument(
        "--dir", default=None, help="manifest folder (default tests/ci_support/trials)"
    )
    p_tri.add_argument(
        "--strategies",
        default=None,
        help="comma-separated manifests that must exist (default S-01 to S-10)",
    )
    p_tri.add_argument(
        "--verify",
        action="store_true",
        help="also collect each manifest's files and report ids that no longer collect",
    )
    p_tri.set_defaults(func=_cmd_trials)

    p_rep = sub.add_parser(
        "report",
        parents=[common],
        help="compare saved `gh run view --json jobs` files of a baseline and a candidate",
        description="Print the baseline median, candidate time, ratio against one fifth of the baseline, W, the bounding job and a verdict per reading.",
        epilog=REPORT_EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    p_rep.add_argument(
        "--baseline",
        nargs="+",
        required=True,
        metavar="FILE",
        help="saved job lists of the unchanged workflow",
    )
    p_rep.add_argument(
        "--candidate",
        nargs="*",
        default=[],
        metavar="FILE",
        help="saved job lists of the candidate runs",
    )
    p_rep.add_argument(
        "--reading",
        choices=["A", "B", "both"],
        default="both",
        help="which reading to print (default both)",
    )
    p_rep.add_argument(
        "--profile", default=None, help="saved profile JSON for the FR-018 budget table"
    )
    p_rep.add_argument(
        "--extension",
        action="store_true",
        help="the inputs already include the extension runs fixed beforehand",
    )
    p_rep.set_defaults(func=_cmd_report)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return EXIT_INPUT if exc.code not in (0, None) else EXIT_OK
    try:
        return args.func(args)
    except InputError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_INPUT


if __name__ == "__main__":
    sys.exit(main())
