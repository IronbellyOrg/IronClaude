"""Check 1 of issue 1672: remove a past fix, keep its tests, and require a real test failure. No model, no network.

Limits. This is not a sandbox: old test code runs on this machine as this user, and can read the user's files and
the parent process's tokens under `/proc`. A fixed path outside `HOME` and `TMPDIR` can carry state between runs.
Removing the fix leaves staged changes, so a test that needs a clean tree fails only without the fix. A test that
starts Python with its own environment can import today's installed code.
"""

from __future__ import annotations

import ast
import contextlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from xml.etree import ElementTree

import common
import items
import testdiff
from fix_removed import plants

from superclaude.cli.evidence.secrets import redact

ALLOWED = ("PATH", "LANG", "LC_ALL")
IMPORTS = "import superclaude, superclaude.pytest_plugin as p; print('@@' + superclaude.__file__); print('@@' + p.__file__)"
RANK = ("failure", "error", "skipped")
MISSING = re.compile(r"(ImportError|ModuleNotFoundError|AttributeError|NameError):|TypeError:.*unexpected keyword argument", re.S)
STAND_INS = ("claude", "gh", "orca")

CUT = "[cut here: the rest of this diff was too long to show]"
items.MEANING["fix_removed"] = "The behaviour the change claims to repair is not protected by its tests."
_frozen_shown = items._shown


def _shown(check: str, case: str, flag: dict, repo: Path) -> str:
    """What a reader sees of check 1: the fix and its tests, each with a share of the room. Others are unchanged."""
    if check != "fix_removed":
        return _frozen_shown(check, case, flag, repo)

    def diff(paths: list) -> str:  # an empty path list would show the whole change
        return items._git(repo, "--literal-pathspecs", "diff", "--no-renames", f"{case}^1", case, "--",
                          *paths) if paths else ""

    documents = [path for _, path in changes(repo, case)
                 if path.endswith(".md") and not path.startswith(("tests/", ".dev/"))]
    code = diff([path for _, path in fix_files(repo, case)]) + diff(documents)
    sides = [redact(code), redact(diff(["tests"]))]
    half = items.SHOWN_MAX // 2
    rooms = [max(half, items.SHOWN_MAX - len(other)) for other in reversed(sides)]
    return "\n".join(text if len(text) <= room else f"{text[:room]}\n{CUT}" for text, room in zip(sides, rooms))


items._shown = _shown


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
    _git(repo, "clone", "-q", "--shared", "--no-checkout", str(repo), str(target))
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
    stand_ins = box / "stand-ins"  # first on PATH, so old test code cannot reach the real programs by name
    stand_ins.mkdir(exist_ok=True)
    for name in STAND_INS:
        (stand_ins / name).write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        (stand_ins / name).chmod(0o755)
    env["PATH"] = f"{stand_ins}{os.pathsep}{env.get('PATH', os.defpath)}"
    return {**env, "HOME": tempfile.mkdtemp(dir=box), "TMPDIR": tempfile.mkdtemp(dir=box),
            "TMUX_TMPDIR": tempfile.mkdtemp(dir=box),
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


def _is_test(path: str) -> bool:
    return path.startswith("tests/") and path.endswith(".py") and Path(path).name.startswith("test_")


def _limit() -> float:
    return common.load_rule(common.ROOT / "rules" / "fix_removed.json", ("test_run_seconds_max",))["test_run_seconds_max"]


def selected(repo: Path, case: str) -> dict[str, set[str] | None]:
    """Each test file to run, with the changed test names that count, or None for every test of the file."""
    found: dict[str, set[str] | None] = {}
    for status, path in changes(repo, case):
        if status == "D" or not _is_test(path):
            continue
        before = "" if status == "A" else _git(repo, "show", f"{case}^1:{path}")
        result = testdiff.changed_tests(before, _git(repo, "show", f"{case}:{path}"))
        if status == "A" or result["helper_changed"]:
            found[path] = None
        elif result["tests"]:
            found[path] = {test["name"] for test in result["tests"]}
    return found


def results(report: Path, path: str, names: set[str] | None) -> dict[tuple, tuple[str, str]]:
    """(state, message, failure text) of each selected test of one file; duplicate entries keep the worst state."""
    module, found = path[:-3].replace("/", "."), {}
    for case in ElementTree.parse(report).iter("testcase"):
        owner, name = case.get("classname", ""), case.get("name", "")
        if owner != module and not owner.startswith(f"{module}."):
            continue
        test = ".".join(filter(None, (owner[len(module) + 1:], name.split("[")[0])))
        if names is not None and test not in names:
            continue
        kind = next((child for tag in RANK for child in case.findall(tag)), None)
        entry = ("passed", "", "") if kind is None else (kind.tag, kind.get("message", ""), kind.text or "")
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


def proving(fixed: dict, first: dict, second: dict) -> list[tuple]:
    """The tests that pass with the fix and fail in their own body in both runs without it."""
    return [key for key, entry in fixed.items() if entry[0] == "passed" and all(
        run.get(key) and run[key][0] == "failure" and not _missing(run[key]) for run in (first, second))]


def classify(case: str, where: str, fixed: dict, first: dict, second: dict) -> dict:
    """The row of one case, over the tests that passed with the fix."""
    passed = [key for key, entry in fixed.items() if entry[0] == "passed"]
    if not passed:
        return _row(case, "left_out", "none", "no selected test passes with the fix")
    if proving(fixed, first, second):
        return _row(case, "ok", "proved", "")
    pairs = [(first.get(key), second.get(key)) for key in passed]
    if all(a and b and a[0] == b[0] and a[0] in ("passed", "skipped") for a, b in pairs):
        names = ", ".join(sorted(f"{key[0]}::{key[2]}" for key in passed))
        evidence = f"{len(passed)} tests pass with the fix and none fails without it: {names}"
        flag = {"id": "not_proved", "kind": "not_proved", "where": where, "evidence": redact(evidence)[:600]}
        return _row(case, "ok", "not_proved", "", [flag])
    return _row(case, "ok", "inconclusive", "without the fix a test errs, misses a name, is absent or changes")


def _name(key: tuple) -> str:
    """`Class.test` of one result entry, as `testdiff` names it."""
    path, owner, name = key
    return ".".join(filter(None, (owner[len(path[:-3]) + 1:], name.split("[")[0])))


def _info(copy: Path, fixed: dict, first: dict, second: dict) -> dict:
    """What the choice of plants needs: the proving tests, the other passing ones, and their sources."""
    proved = proving(fixed, first, second)
    others = [key for key, entry in fixed.items() if entry[0] == "passed" and key not in proved]
    return {"proving": [(key[0], _name(key), [first[key], second[key]]) for key in proved],
            "passing": [(key[0], _name(key)) for key in others],
            "stable": all(key in first and key in second and first[key][0] == second[key][0] in ("passed", "skipped")
                          for key in others),
            "sources": {key[0]: (copy / key[0]).read_text(encoding="utf-8") for key in proved}}


def _only_reads(info: dict) -> bool:
    """Whether every proving test calls `read_text`: a proof about wording."""
    found = [plants.functions(ast.parse(info["sources"][path])).get(name) for path, name, _ in info["proving"]]
    return all(node and "read_text" in plants._calls(node) for node in found)  # an inherited test is not in the file


def detail(case: str, box: Path, repo: Path = common.REPO, limit: float | None = None,
           weaken: tuple | None = None) -> tuple[dict, dict]:
    """The row of one case and what `plants` needs; `weaken` is (way, {test file: test names})."""
    info: dict = {"proving": [], "passing": [], "stable": False, "sources": {}}
    try:
        limit = _limit() if limit is None else limit
        fixed, removed = clone(case, box / "with", repo), clone(case, box / "without", repo)
        remove_fix(removed, case)
        for path, names in (weaken[1] if weaken else {}).items():
            for copy in (fixed, removed):
                weaker = plants.rewrite((copy / path).read_text(encoding="utf-8"), set(names), weaken[0])
                if weaker is None:
                    raise ValueError(f"the way {weaken[0]} does not apply to {path}")
                (copy / path).write_text(weaker, encoding="utf-8")
        for copy in (fixed, removed):
            if row := probe(case, copy, box, limit):
                return row, info
        files = selected(repo, case)
        if not files:
            return _row(case, "left_out", "none", "no changed test function"), info
        runs = []
        for label, copy in (("with", fixed), ("without-1", removed), ("without-2", removed)):
            start = time.monotonic()
            runs.append(_run_all(copy, box, files, limit))
            name = case + (":weakened" if weaken else "")
            print(f"@time {name} {label} {time.monotonic() - start:.1f}", flush=True)
        row = classify(case, location(repo, case), *runs)
        if row["outcome"] == "proved":
            info = _info(fixed, *runs)
            if _only_reads(info):
                row["reason"] = "text_only"
        return row, info
    except TimeoutError as err:
        return _row(case, "left_out", "none", str(err)), info
    except Exception as err:  # one case that cannot run is a broken row, never a clean one
        return _row(case, "broken", "none", str(err)), info


def run(case: str, box: Path, repo: Path = common.REPO, limit: float | None = None, weaken: tuple | None = None) -> dict:
    """Run the changed tests once with the fix and twice without it, and sort the case."""
    return detail(case, box, repo, limit, weaken)[0]


def _expect(row: dict, case: str, outcome: str) -> dict:
    """A control row: `broken` when the answer differs from the known one."""
    wrong = (row["state"], row["outcome"]) != ("ok", outcome)
    reason = f"expected {outcome}, got {row['state']} {row['outcome']} {row['reason']}"[:300] if wrong else row["reason"]
    return {**row, "case": case, "role": "control", "state": "broken" if wrong else "ok", "reason": reason}


def _unrelated(box: Path) -> dict:
    """A made-up fix whose failing test fails with and without it, beside one that passes."""
    repo = box / "made-up"
    files = {"src/superclaude/__init__.py": "", "src/superclaude/pytest_plugin.py": "", "src/superclaude/a.py": "A = 1\n"}
    test = "def test_passes():\n    assert True\n\n\ndef test_fails_anyway():\n    assert False\n"
    for made, message in ((files, "before"), ({"src/superclaude/a.py": "A = 2\n", "tests/test_a.py": test}, "fix")):
        for name, content in made.items():
            (repo / name).parent.mkdir(parents=True, exist_ok=True)
            (repo / name).write_text(content, encoding="utf-8")
        if message == "before":
            _git(repo, "init", "-q")
        _git(repo, "add", "-A")
        _git(repo, "-c", "user.name=control", "-c", "user.email=control@local", "commit", "-qm", message)
    return run(_git(repo, "rev-parse", "HEAD").strip(), box, repo)


def controls(box: Path, repo: Path = common.REPO, listed: list | None = None) -> list[dict]:
    """Each plant weakened and unchanged, and the unrelated failure, each in its own box."""
    if listed is None:
        listed = json.loads((Path(__file__).resolve().parent / "plants.json").read_text(encoding="utf-8"))
    rows = []
    for plant in listed:
        case = plant["case"]
        for name, weaken, outcome in ((f"{case}:weakened", (plant["way"], plant["tests"]), "not_proved"),
                                      (case, None, "proved")):
            with common.box() as own:
                rows.append(_expect(run(case, own, repo, weaken=weaken), name, outcome))
    with common.box() as own:
        rows.append(_expect(_unrelated(own), "unrelated-failure", "not_proved"))
    return rows


def pool(repo: Path, rule: dict) -> list[str]:
    """Landed pull requests titled `fix` that change a test file and a `.py` or `.sh` file under `src/`."""
    log = _git(repo, "log", "--first-parent", "--diff-merges=first-parent", "--name-status", "--no-renames",
               f"--since={rule['since']}", "--format=%x00%H%x01%s%x01%b%x02", rule["base_commit"])
    found = []
    for block in log.split("\x00")[1:]:
        head, _, files = block.partition("\x02")
        commit, subject, body = head.split("\x01", 2)
        if subject.startswith("Merge pull request #"):
            title = body.strip().split("\n")[0]
        elif re.search(r"\(#\d+\)$", subject.rstrip()):
            title = subject
        else:
            continue
        rows = [line.split("\t", 1) for line in files.strip().split("\n") if "\t" in line]
        if (title.lower().startswith("fix") and any(s != "D" and _is_test(p) for s, p in rows)
                and any(p.startswith("src/") and p.endswith((".py", ".sh")) for _, p in rows)):
            found.append(commit)
    return found


def screen(case: str, box: Path, repo: Path = common.REPO, limit: float | None = None) -> str | None:
    """Why the case cannot run, or None. It never removes the fix, so it says nothing about flags."""
    folder = Path(tempfile.mkdtemp(prefix="screen-", dir=box))  # `prepare` gives one box to a case and its replacements
    try:
        limit = _limit() if limit is None else limit
        copy = clone(case, folder / "with", repo)
        if row := probe(case, copy, folder, limit):
            return row["reason"]
        files = selected(repo, case)
        if not files:
            return "no changed test function"
        states = _run_all(copy, folder, files, limit).values()
        return None if any(entry[0] == "passed" for entry in states) else "no selected test passes with the fix"
    except Exception as err:  # a case that cannot run is replaced, with the reason kept
        return redact(str(err))[:300]
    finally:
        shutil.rmtree(folder, ignore_errors=True)
