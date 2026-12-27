"""Check 1 of issue 1672: remove a past fix, keep its tests, and require a real test failure. No model, no network.

Limits. This is not a sandbox: old test code runs on this machine as this user, and can read the user's files and
the parent process's tokens under `/proc`. A fixed path outside `HOME` and `TMPDIR` can carry state between runs.
Removing the fix leaves staged changes, so a test that needs a clean tree fails only without the fix. A test that
starts Python with its own environment can import today's installed code.
"""

from __future__ import annotations

import contextlib
import os
import re
import signal
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree

import common
import testdiff

from superclaude.cli.evidence.secrets import redact

ALLOWED = ("PATH", "LANG", "LC_ALL")
IMPORTS = "import superclaude, superclaude.pytest_plugin as p; print('@@' + superclaude.__file__); print('@@' + p.__file__)"
RANK = ("failure", "error", "skipped")
MISSING = re.compile(r"(ImportError|ModuleNotFoundError|AttributeError|NameError):|TypeError:.*unexpected keyword argument", re.S)


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(["git", "--literal-pathspecs", "-C", str(repo), *args],
                          capture_output=True, text=True, env=common.git_env())
    if done.returncode:
        raise ValueError(f"git {args[0]} failed: {done.stderr.strip()[:200]}")
    return done.stdout


def clone(case: str, target: Path, repo: Path = common.REPO) -> Path:
    """A copy of the repository at the case commit with no remote; the source is only read."""
    if not case or case.startswith("-"):
        raise ValueError(f"refused case: {case!r}")
    _git(repo, "clone", "-q", "--no-hardlinks", "--no-checkout", str(repo), str(target))
    _git(target, "checkout", "-q", "--detach", case)
    for name in _git(target, "remote").split():
        _git(target, "remote", "remove", name)
    return target


def changes(repo: Path, case: str) -> list[tuple[str, str]]:
    """(status, path) of every file the case changed; a rename is one delete and one add."""
    out = _git(repo, "diff", "-z", "--name-status", "--no-renames", f"{case}^1", case).split("\0")
    return list(zip(out[:-1:2], out[1::2]))


def fix_files(repo: Path, case: str) -> list[tuple[str, str]]:
    """The changed files that make up the fix: all but tests, task records and documentation."""
    return [(s, p) for s, p in changes(repo, case) if not (p.startswith(("tests/", ".dev/")) or p.endswith(".md"))]


def location(repo: Path, case: str) -> str:
    """One git path that covers every file of the fix, so that a diff of it is never empty."""
    paths = [path for _, path in fix_files(repo, case)]
    return (os.path.commonpath(paths) if paths else "") or "."


def remove_fix(copy: Path, case: str) -> None:
    """Put every file of the fix back to the first parent."""
    for status, path in sorted(fix_files(copy, case), key=lambda pair: pair[0] != "A"):  # removals first: a file may become a folder
        if status == "A":
            _git(copy, "rm", "-q", "-f", "--", path)
        else:
            _git(copy, "checkout", "-q", f"{case}^1", "--", path)


def environment(copy: Path, box: Path) -> dict[str, str]:
    """The environment of one run of copied code: a short allow list and its own empty HOME and TMPDIR."""
    env = {key: os.environ[key] for key in ALLOWED if key in os.environ}
    return {**env, "HOME": tempfile.mkdtemp(dir=box), "TMPDIR": tempfile.mkdtemp(dir=box),
            "PYTHONPATH": str(copy / "src"), "PYTHONDONTWRITEBYTECODE": "1", "UV_OFFLINE": "1"}


def launch(args: list[str], copy: Path, box: Path, log: Path, limit: float) -> int | None:
    """The exit code, or None past the limit. The whole process group is killed on every way out."""
    with log.open("wb") as out:
        process = subprocess.Popen(args, cwd=copy, env=environment(copy, box), stdin=subprocess.DEVNULL,
                                   stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
        try:
            return process.wait(timeout=limit)
        except subprocess.TimeoutExpired:
            return None
        finally:
            with contextlib.suppress(ProcessLookupError):
                os.killpg(process.pid, signal.SIGKILL)
            process.wait()


def _row(case: str, state: str, outcome: str, reason: str, flags: list | None = None) -> dict:
    return {"check": "fix_removed", "case": case, "role": "pilot", "state": state, "reason": redact(reason)[:300],
            "outcome": outcome, "flags": flags or [], "seconds": 0, "freeze": "pilot"}


def probe(case: str, copy: Path, box: Path, limit: float) -> dict | None:
    """A broken row when this copy cannot be trusted to run its own code, else None."""
    log = Path(tempfile.mkdtemp(dir=box)) / "probe.txt"
    code = launch([sys.executable, "-c", IMPORTS], copy, box, log, limit)
    found = log.read_text(encoding="utf-8", errors="replace").split("\n")
    if code != 0:
        return _row(case, "broken", "none", f"the import probe failed (exit {code})")
    inside = (copy / "src").resolve()
    paths = [line[2:] for line in found if line.startswith("@@")]  # a warning during import is not a path
    if len(paths) != 2:
        return _row(case, "broken", "none", "the import probe did not report where both modules come from")
    outside = [line for line in paths if not Path(line).resolve().is_relative_to(inside)]
    return _row(case, "broken", "none", f"superclaude is imported from outside the copy: {outside[0]}") if outside else None


def selected(repo: Path, case: str) -> dict[str, set[str] | None]:
    """Each test file to run, with the changed test names that count, or None for every test of the file."""
    found: dict[str, set[str] | None] = {}
    for status, path in changes(repo, case):
        if status == "D" or not (path.startswith("tests/") and path.endswith(".py") and Path(path).name.startswith("test_")):
            continue
        before = "" if status == "A" else _git(repo, "show", f"{case}^1:{path}")
        result = testdiff.changed_tests(before, _git(repo, "show", f"{case}:{path}"))
        if status == "A" or result["helper_changed"]:
            found[path] = None
        elif result["tests"]:
            found[path] = {test["name"] for test in result["tests"]}
    return found


def results(report: Path, path: str, names: set[str] | None) -> dict[tuple, tuple[str, str]]:
    """(state, message) of each selected test of one file; duplicate entries keep the worst state."""
    module, found = path[:-3].replace("/", "."), {}
    for case in ElementTree.parse(report).iter("testcase"):
        owner, name = case.get("classname", ""), case.get("name", "")
        if owner != module and not owner.startswith(f"{module}."):
            continue
        test = ".".join(filter(None, (owner[len(module) + 1:], name.split("[")[0])))
        if names is not None and test not in names:
            continue
        kind = next((child for tag in RANK for child in case.findall(tag)), None)
        entry = ("passed", "") if kind is None else (kind.tag, kind.get("message", ""))
        key = (path, owner, name)
        if key not in found or _rank(entry[0]) < _rank(found[key][0]):
            found[key] = entry
    return found


def _rank(state: str) -> int:
    return RANK.index(state) if state in RANK else len(RANK)


def _run_all(copy: Path, box: Path, files: dict, limit: float) -> dict[tuple, tuple[str, str]]:
    """One pytest call for each selected file, so that one file cannot hide another."""
    found = {}
    for path, names in files.items():
        folder = Path(tempfile.mkdtemp(dir=box))
        report = folder / "result.xml"
        code = launch([sys.executable, "-m", "pytest", path, "-p", "no:cacheprovider", "--rootdir", ".",
                       f"--junitxml={report}"], copy, box, folder / "output.txt", limit)
        if code is None:
            raise TimeoutError(f"a test run passed the time limit of {limit} s: {path}")
        if not report.is_file():
            raise ValueError(f"a test run wrote no result file (exit {code}): {path}")
        found.update(results(report, path, names))
    return found


def _missing(entry: tuple[str, str]) -> bool:
    return bool(MISSING.match(entry[1]))


def classify(case: str, where: str, fixed: dict, first: dict, second: dict) -> dict:
    """The row of one case, over the tests that passed with the fix."""
    passed = [key for key, entry in fixed.items() if entry[0] == "passed"]
    if not passed:
        return _row(case, "left_out", "none", "no selected test passes with the fix")
    pairs = {key: (first.get(key), second.get(key)) for key in passed}
    if any(all(e and e[0] == "failure" and not _missing(e) for e in pair) for pair in pairs.values()):
        return _row(case, "ok", "proved", "")
    if all(a and b and a[0] == b[0] and a[0] in ("passed", "skipped") for a, b in pairs.values()):
        names = ", ".join(sorted(f"{key[0]}::{key[2]}" for key in passed))
        evidence = f"{len(passed)} tests pass with the fix and none fails without it: {names}"
        flag = {"id": "not_proved", "kind": "not_proved", "where": where, "evidence": redact(evidence)[:600]}
        return _row(case, "ok", "not_proved", "", [flag])
    return _row(case, "ok", "inconclusive", "without the fix a test errs, misses a name, is absent or changes")


def run(case: str, box: Path, repo: Path = common.REPO, limit: float | None = None) -> dict:
    """Run the changed tests once with the fix and twice without it, and sort the case."""
    try:
        if limit is None:
            limit = common.load_rule(common.ROOT / "rules" / "fix_removed.json",
                                     ("test_run_seconds_max",))["test_run_seconds_max"]
        fixed, removed = clone(case, box / "with", repo), clone(case, box / "without", repo)
        remove_fix(removed, case)
        for copy in (fixed, removed):
            if row := probe(case, copy, box, limit):
                return row
        files = selected(repo, case)
        if not files:
            return _row(case, "left_out", "none", "no changed test function")
        return classify(case, location(repo, case), *(_run_all(copy, box, files, limit) for copy in (fixed, removed, removed)))
    except TimeoutError as err:
        return _row(case, "left_out", "none", str(err))
    except Exception as err:  # one case that cannot run is a broken row, never a clean one
        return _row(case, "broken", "none", str(err))
