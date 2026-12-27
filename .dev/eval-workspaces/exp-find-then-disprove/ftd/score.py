"""The scorer command: read the saved records and write the result file.

The markers, the freeze file and the pass-rule file are read with the functions of `ftd/freeze.py`. Exit code 0: a result was written (PASS or FAIL).
1: no verdict yet. 2: bad input, records that contradict each other, or any other error. Only 0 writes.
"""

import argparse
import os
import sys
import tempfile
from pathlib import Path

from . import formats, freeze, passrule, result, robustness

_INPUTS = ("cases", "rows", "checks", "labels", "freeze", "rule")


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
    except (freeze.BadInput, formats.FormatError, robustness.ScoreError, OSError) as error:
        print(f"bad input: {error}", file=sys.stderr)
        return 2
    except Exception as error:  # a crash must not exit 1, the no-verdict code (plan decision P11)
        print(f"bad input: {type(error).__name__}", file=sys.stderr)
        return 2
    return 0


def _score(given):
    """Read in the order of plan decision P8, then write; nothing is written unless all of it succeeds."""
    saved = freeze.read_object(given.freeze, "study", "root_hash")
    study, root_hash = saved["study"], saved["root_hash"]
    checks = formats.read_records(given.checks, "ftd-check/1")
    for folder in (given.markers, given.results):
        if not folder.is_dir():
            raise freeze.BadInput(f"{folder}: no such folder")
    marker_files = sorted(given.markers.glob("*.json"))
    markers = [freeze.marker_outcome(path, given.results) for path in marker_files]
    out = _output(given, freeze.plain_name(study, given.freeze), marker_files)
    cases, rows, labels, rule = [], [], [], None
    if all(check["passed"] for check in checks):
        cases = formats.read_records(given.cases, "ftd-case-list/1")
        rows = formats.read_records(given.rows, "ftd-repeat-row/1")
        labels = formats.read_records(given.labels, "ftd-label/1")
        rule = _rule(given.rule)
    _write(out, result.render(cases, rows, labels, checks, rule, markers, study, root_hash).encode("utf-8"))


def _rule(path):
    rule = freeze.read_object(path)
    if set(rule) != set(passrule.RULE) or not all(type(value) is int for value in rule.values()):
        raise freeze.BadInput(f"{path}: needs exactly the pass-rule keys, each a whole number")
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
        raise freeze.BadInput(f"{given.out}: the output would replace a saved record")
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
