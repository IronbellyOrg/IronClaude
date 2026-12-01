"""Final scope check of the plan: did anything change outside the places the plan may write to? (no network, read only)

Run from anywhere inside the checkout:

    uv run python -I .dev/estimation/tools/scope_check.py [--baseline <folder>] [--repo <root>]

The check reads the three baseline files that Task 1 saved in the package's ``artifacts/`` folder
(``base-commit.txt``, ``untracked-baseline.txt``, ``ignored-baseline.txt``) and lists

* the tracked changes against the saved commit (``git diff --name-only <saved commit>``), never against a remote ref;
* the files that are untracked now (``git ls-files --others --exclude-standard``) minus the untracked baseline;
* the ignored files under ``.claude/`` now (``git ls-files --others --ignored --exclude-standard -- .claude``) minus the
  ignored baseline.

It passes only when every listed path lies under ``.dev/estimation/``, this package's folder (in ``.dev/tasks/to-do/`` or,
once the package has been finished, in ``.dev/tasks/done/``), ``.dev/reflect/`` or ``docs/memory/reflect/``. It prints each
path outside them. The allowed places are never widened and no path is hidden: a path outside them fails the check even when
it was there before the plan started. When the baseline files prove that such a path was already present at the start (a
path that was untracked or ignored in the baseline and is a tracked change now, for example because it was staged since),
it is printed in a second, labelled section, so the reader can tell it from a change the plan made. An optional fourth
file, ``tracked-baseline.txt`` (tracked changes, for example files staged by earlier planning runs, that were already present
before the plan started), is subtracted from the tracked changes like the untracked and ignored baselines are, and the paths
it removes are still printed in their own labelled list. Exit code 0 for a pass,
1 for a fail, 2 when the baseline cannot be read or git fails.
"""
from __future__ import annotations

import argparse
import posixpath
import re
import subprocess
import sys
from pathlib import Path

PACKAGE = "TASK-WF-designSpecR1-20261129-033303"
DEFAULT_BASELINE = f".dev/tasks/to-do/{PACKAGE}/artifacts"
FIXED_PLACES = (".dev/estimation/", ".dev/reflect/", "docs/memory/reflect/")
BASELINE_FILES = ("base-commit.txt", "untracked-baseline.txt", "ignored-baseline.txt")
# Optional fourth file: tracked changes that were already present (staged or modified) before the plan started.
TRACKED_BASELINE_FILE = "tracked-baseline.txt"
KIND_TRACKED = "tracked change"
KIND_UNTRACKED = "new untracked file"
KIND_IGNORED = "new ignored file under .claude/"
SECOND_SECTION = "Listed but outside the plan's places, present in the baseline or made before the plan started"
FIRST_SECTION = "Paths outside the allowed places"
_ESCAPES = {"n": 10, "t": 9, "r": 13, "a": 7, "b": 8, "f": 12, "v": 11, '"': 34, "\\": 92}


class ScopeError(Exception):
    """The check cannot run: a baseline file is missing or unreadable, or git failed."""


def unquote(line):
    """A path as git prints it: a quoted C-style string when it holds special characters, else the text itself."""
    line = line.rstrip("\n")
    if not (len(line) >= 2 and line.startswith('"') and line.endswith('"')):
        return line
    raw, out, i = line[1:-1], bytearray(), 0
    while i < len(raw):
        c = raw[i]
        if c != "\\" or i + 1 >= len(raw):
            out += c.encode("utf-8")
            i += 1
        elif raw[i + 1] in _ESCAPES:
            out.append(_ESCAPES[raw[i + 1]])
            i += 2
        elif re.fullmatch(r"[0-7]{3}", raw[i + 1:i + 4]):
            out.append(int(raw[i + 1:i + 4], 8))
            i += 4
        else:
            out += raw[i:i + 2].encode("utf-8")
            i += 2
    return out.decode("utf-8", errors="replace")


def git(repo, *args):
    """The non-empty output lines of one read-only git command run at the root of ``repo``."""
    cmd = ["git", "-C", str(repo), "-c", "core.quotePath=false", *args]
    done = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if done.returncode != 0:
        raise ScopeError(f"git {' '.join(args)} failed ({done.returncode}): {done.stderr.strip()}")
    return [unquote(line) for line in done.stdout.splitlines() if line.strip()]


def repo_root(start):
    top = git(start, "rev-parse", "--show-toplevel")
    if not top:
        raise ScopeError(f"{start} is not inside a git checkout")
    return Path(top[0])


def read_baseline(folder):
    """``(saved commit, untracked baseline set, ignored baseline set)`` from the three files of ``folder``."""
    folder = Path(folder)
    texts = {}
    for name in BASELINE_FILES:
        path = folder / name
        if not path.is_file():
            raise ScopeError(f"baseline file missing: {path}")
        texts[name] = path.read_text(encoding="utf-8")
    commit = texts["base-commit.txt"].strip()
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ScopeError(f"{folder / 'base-commit.txt'} does not hold a 40-character commit hash")

    def paths(name):
        return {unquote(ln) for ln in texts[name].splitlines() if ln.strip()}

    return commit, paths("untracked-baseline.txt"), paths("ignored-baseline.txt")


def read_tracked_baseline(folder):
    """Paths of ``tracked-baseline.txt`` (tracked changes already present when the plan started); empty when the file is absent."""
    path = Path(folder) / TRACKED_BASELINE_FILE
    if not path.is_file():
        return set()
    return {unquote(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()}


def package_places(root, baseline_folder):
    """The folder of this package, and its twin in ``.dev/tasks/done/`` where a finished package is moved to."""
    try:
        rel = posixpath.normpath(Path(baseline_folder).resolve().parent.relative_to(Path(root).resolve()).as_posix()) + "/"
    except ValueError as err:
        raise ScopeError(f"the baseline folder {baseline_folder} is not inside the checkout {root}") from err
    places = [rel]
    if "/to-do/" in rel:
        places.append(rel.replace("/to-do/", "/done/", 1))
    return tuple(places)


def is_allowed(path, places):
    """True when the normalised path lies under one of the places (each ends with a slash)."""
    norm = posixpath.normpath(path)
    if norm.startswith("/") or norm == ".." or norm.startswith("../"):
        return False
    return any(norm.startswith(p) for p in places)


def listing(root, commit, untracked_base, ignored_base, tracked_base=frozenset()):
    """``{path: [kind, ...]}`` of everything the three rules list (a tracked change also in ``tracked_base`` is left out)."""
    found = {}
    for path in git(root, "diff", "--name-only", commit):
        if path not in tracked_base:
            found.setdefault(path, []).append(KIND_TRACKED)
    for path in git(root, "ls-files", "--others", "--exclude-standard"):
        if path not in untracked_base:
            found.setdefault(path, []).append(KIND_UNTRACKED)
    for path in git(root, "ls-files", "--others", "--ignored", "--exclude-standard", "--", ".claude"):
        if path not in ignored_base:
            found.setdefault(path, []).append(KIND_IGNORED)
    return found


def check(repo=".", baseline=None):
    """Run the check; return a dict with the saved commit, the allowed places, everything listed and the two outside lists."""
    root = repo_root(repo)
    baseline_folder = Path(baseline).resolve() if baseline else root / DEFAULT_BASELINE
    commit, untracked_base, ignored_base = read_baseline(baseline_folder)
    places = FIXED_PLACES + package_places(root, baseline_folder)
    tracked_base = read_tracked_baseline(baseline_folder)
    found = listing(root, commit, untracked_base, ignored_base, tracked_base)
    outside = sorted(p for p in found if not is_allowed(p, places))
    proven = [p for p in outside if p in untracked_base or p in ignored_base]
    unexplained = [p for p in outside if p not in proven]
    # the tracked changes left out because the fourth baseline file records them: never hidden, always counted and named
    left_out = sorted(p for p in git(root, "diff", "--name-only", commit) if p in tracked_base)
    return {"commit": commit, "places": places, "listed": found, "outside": outside, "unexplained": unexplained,
            "proven": proven, "tracked_baseline_left_out": left_out, "passed": not outside}


def report(result):
    """The lines the command prints."""
    found = result["listed"]
    counts = {k: sum(k in kinds for kinds in found.values()) for k in (KIND_TRACKED, KIND_UNTRACKED, KIND_IGNORED)}
    lines = [f"scope check against the saved commit {result['commit']}",
             "allowed places: " + ", ".join(result["places"]),
             f"listed: {len(found)} paths ({counts[KIND_TRACKED]} {KIND_TRACKED}s, {counts[KIND_UNTRACKED]} {KIND_UNTRACKED}s, "
             f"{counts[KIND_IGNORED]} {KIND_IGNORED.replace('file', 'files')})"]
    left_out = result.get("tracked_baseline_left_out", [])
    lines.append(f"tracked changes left out because {TRACKED_BASELINE_FILE} records them as present before the plan started ({len(left_out)}):")
    lines += [f"  {p}" for p in left_out] or ["  none"]
    lines.append(f"{FIRST_SECTION} ({len(result['unexplained'])}):")
    lines += [f"  {p}  [{', '.join(found[p])}]" for p in result["unexplained"]] or ["  none"]
    lines.append(f"{SECOND_SECTION} ({len(result['proven'])}):")
    lines += [f"  {p}  [{', '.join(found[p])}]" for p in result["proven"]] or ["  none"]
    if result["passed"]:
        lines.append("RESULT: PASS, every listed path lies under an allowed place")
    else:
        lines.append(f"RESULT: FAIL, {len(result['outside'])} listed paths lie outside the allowed places "
                     f"({len(result['unexplained'])} not explained by the baseline files, {len(result['proven'])} present in the baseline)")
    return lines


def main(argv=None):
    parser = argparse.ArgumentParser(description="Final scope check of the plan.")
    parser.add_argument("--baseline", help=f"folder with the three baseline files (default {DEFAULT_BASELINE} of the checkout)")
    parser.add_argument("--repo", default=".", help="a folder inside the checkout (default: the current folder)")
    args = parser.parse_args(argv)
    try:
        result = check(args.repo, args.baseline)
    except ScopeError as err:
        print(f"scope check could not run: {err}")
        return 2
    print("\n".join(report(result)))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
