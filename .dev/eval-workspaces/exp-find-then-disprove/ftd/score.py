"""The scorer command: read the saved records and write the result file.

The only module of the scorer that reads or writes a file. Exit code 0: a result was written (PASS or FAIL).
1: no verdict yet. 2: bad input, records that contradict each other, or any other error. Only 0 writes.
"""

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

from . import formats, passrule, result, robustness

_INPUTS = ("cases", "rows", "checks", "labels", "freeze", "rule")


class BadInput(ValueError):
    """An input or output path the command refuses."""


def main(arguments):
    parser = argparse.ArgumentParser(prog="score_study.py", description=__doc__.splitlines()[0])
    for name in (*_INPUTS, "markers", "results", "out"):
        parser.add_argument(f"--{name}", required=True, type=Path)
    try:
        given = parser.parse_args(arguments)
    except SystemExit as stop:
        return stop.code
    try:
        _score(given)
    except robustness.NoVerdict as error:
        print(f"no verdict: {error}", file=sys.stderr)
        return 1
    except (BadInput, formats.FormatError, robustness.ScoreError, OSError) as error:
        print(f"bad input: {error}", file=sys.stderr)
        return 2
    except Exception as error:  # a crash must not exit 1, the no-verdict code (plan decision P11)
        print(f"bad input: {type(error).__name__}", file=sys.stderr)
        return 2
    return 0


def _score(given):
    """Read in the order of plan decision P8, then write; nothing is written unless all of it succeeds."""
    freeze = _object(given.freeze, "study", "root_hash")
    study, root_hash = freeze["study"], freeze["root_hash"]
    checks = formats.read_records(given.checks, "ftd-check/1")
    for folder in (given.markers, given.results):
        if not folder.is_dir():
            raise BadInput(f"{folder}: no such folder")
    marker_files = sorted(given.markers.glob("*.json"))
    markers = [_marker(path, given.results) for path in marker_files]
    out = _output(given, _name(study, given.freeze), marker_files)
    cases, rows, labels, rule = [], [], [], None
    if all(check["passed"] for check in checks):
        cases = formats.read_records(given.cases, "ftd-case-list/1")
        rows = formats.read_records(given.rows, "ftd-repeat-row/1")
        labels = formats.read_records(given.labels, "ftd-label/1")
        rule = _rule(given.rule)
    _write(out, result.render(cases, rows, labels, checks, rule, markers, study, root_hash).encode("utf-8"))


def _object(path, *keys):
    """A JSON object that holds each of `keys` as a text."""
    try:
        value = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=formats._no_doubled_key)
    except (ValueError, RecursionError):
        raise BadInput(f"{path}: not a JSON file, or a key is written twice") from None
    if not isinstance(value, dict) or not all(isinstance(value.get(key), str) for key in keys):
        raise BadInput(f"{path}: needs an object with {', '.join(keys)}")
    return value


def _name(study, source):
    """A study name is one folder name under the results folder."""
    if study in ("", ".", "..") or Path(study).name != study:
        raise BadInput(f"{source}: the study is not a plain name")
    return study


def _marker(path, results):
    """One marker with its outcome: the last line of its study's result file (plan decision P2)."""
    study = _name(_object(path, "study")["study"], path)
    found = results / study / "result.md"
    lines = found.read_text(encoding="utf-8", errors="replace").splitlines() if found.is_file() else []
    last = lines[-1] if lines else ""
    return {"study": study, "outcome": last if last in ("PASS", "FAIL") else "no result"}


def _rule(path):
    rule = _object(path)
    if set(rule) != set(passrule.RULE) or not all(type(value) is int for value in rule.values()):
        raise BadInput(f"{path}: needs exactly the pass-rule keys, each a whole number")
    return rule


def _same(one, other):
    return one.resolve() == other.resolve() or (one.exists() and other.exists() and os.path.samefile(one, other))


def _output(given, study, marker_files):
    """The resolved output path, refused when writing it would replace a saved record (plan decision P11)."""
    out, results = given.out.resolve(), given.results.resolve()
    own = results / study / "result.md"  # not resolved: a link there must not lead to another file
    records = [getattr(given, name) for name in _INPUTS] + marker_files
    records += [path for path in results.glob("*/result.md") if path != own]
    stray = out.is_relative_to(results) and out != own
    if any(_same(out, path) for path in records) or stray or out.is_relative_to(given.markers.resolve()):
        raise BadInput(f"{given.out}: the output would replace a saved record")
    return out


def _write(path, data):
    """Replace the file in one step, so that a failure leaves an older result as it is."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=path.parent, prefix=".result-")
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
        os.chmod(temporary, 0o644)
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)
