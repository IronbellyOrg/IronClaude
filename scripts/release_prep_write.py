#!/usr/bin/env python3
"""Writer for /sc:release-prep: the fixed edits of a release prep and its two commits.

Calls, each safe to rerun (what is already done stays as it is):
  edit X.Y.Z                    set the version in two files, cut the changelog, regenerate
                                the retire data
  commit X.Y.Z --base REF       check, stage the five prep paths, check, make the prep commit
  commit-docs X.Y.Z --base REF  check the five paths are untouched, stage what the docs update
                                wrote, check --docs, make the docs commit

REF is the ref release_prep.py check takes (origin/<development branch>). scripts/release_prep.py
stays read-only and owns every rule and every check; this script imports it by name and only
writes. The release notes are written by the session, not here. A failed check leaves the
last line release_prep.py printed; git runs with an argument list, never through a shell.
Python 3.10, standard library only.
"""

from __future__ import annotations

import argparse
import datetime
import os
import re
import subprocess
import sys
from pathlib import Path

import release_prep as rp

PYPROJECT, INIT, CHANGELOG, RETIRE_DATA = rp.PREP_PATHS


def _fail(text: str) -> int:
    print(f"release_prep_write: {text}", file=sys.stderr)
    return 1


def _write(path: str, text: str) -> None:
    """Write only when the text changed, so a rerun touches nothing."""
    if Path(path).read_text(encoding="utf-8") != text:
        Path(path).write_text(text, encoding="utf-8")


def _version_line(key: str) -> str:
    return rf'^({key}\s*=\s*")[^"]+'


def _set_version(path: str, key: str, version: str) -> None:
    text = Path(path).read_text(encoding="utf-8")
    new = re.sub(_version_line(key), rf"\g<1>{version}", text, count=1, flags=re.M)
    _write(path, new)


def _cut_changelog(version: str) -> str | None:
    """Move [Unreleased] into a new dated section; a text for a refusal, or None when done."""
    text = Path(CHANGELOG).read_text(encoding="utf-8")
    if rp._section(text, version) is not None:
        return None  # already cut: leave it as it is
    held = rp._section(text, "Unreleased")
    if held is None or not any(line.strip() for line in held):
        return "CHANGELOG.md has no [Unreleased] text to cut"
    lines = text.splitlines()
    start = next(
        i for i, line in enumerate(lines) if line.startswith("## [Unreleased]")
    )
    link = f"Read the [{version} release notes](docs/releases/v{version}.md)."
    cut = [
        "",
        f"## [{version}] - {datetime.date.today()}",
        "",
        link,
        "",
        *"\n".join(held).strip("\n").split("\n"),
        "",
    ]
    lines[start + 1 : start + 1 + len(held)] = cut
    _write(CHANGELOG, "\n".join(lines) + "\n")
    return None


def _regenerate_retire_data() -> str | None:
    """Run the generator with the tags SOURCE_TAGS holds plus the newest release tag."""
    listed = re.search(
        r"SOURCE_TAGS\s*=\s*\(([^)]*)\)", Path(RETIRE_DATA).read_text(encoding="utf-8")
    )
    held = re.findall(r'"([^"]+)"', listed.group(1)) if listed else []
    tags = rp._tags()
    if tags is None:
        return "the tag list of origin could not be read"
    newest = "v" + ".".join(map(str, tags[-1]))
    names = sorted(
        (name for name in {*held, newest} if rp._TAG.fullmatch(name)),
        key=lambda name: rp._vt(name[1:]),
    )
    command = [sys.executable, rp.GENERATOR]
    for name in names:
        command += ["--tag", name]
    if subprocess.run(command).returncode:
        return "the retire-data generator failed"
    return None


def edit(version: str) -> int:
    # Every refusal that can be known comes before the first write and the remote read.
    if rp._origin() is None:
        return _fail("origin is missing, not on GitHub, or the upstream project")
    versions = ((PYPROJECT, "version"), (INIT, "__version__"))
    for path, key in versions:
        text = Path(path).read_text(encoding="utf-8")
        if not re.search(_version_line(key), text, flags=re.M):
            return _fail(f"{path} has no {key} line")
    problem = _cut_changelog(version)  # writes only when it does not refuse
    if problem:
        return _fail(problem)
    for path, key in versions:
        _set_version(path, key, version)
    problem = _regenerate_retire_data()
    if problem:
        return _fail(problem)
    print(f"release_prep_write: edit done for {version}")
    return 0


class _GitError(Exception):
    pass


def _git(
    *args: str, ok: tuple[int, ...] = (0,), show: bool = False
) -> subprocess.CompletedProcess:
    """Run git with an argument list; an exit outside `ok` stops the call with what git said.
    `show` lets git print its own output (a commit's hook messages) instead of capturing it."""
    done = subprocess.run(["git", *args], capture_output=not show)
    if done.returncode not in ok:
        said = (done.stderr or b"").decode(errors="replace").strip()
        raise _GitError(f"git {args[0]} failed (exit {done.returncode}) {said}".strip())
    return done


def _prep_paths(version: str) -> list[str]:
    return [*rp.PREP_PATHS, rp._notes_path(version)]


def commit(version: str, base: str) -> int:
    paths = _prep_paths(version)
    if rp.main(["check", version, "--base", base]):
        return 1
    if not _git("status", "--porcelain=v1", "-z", "--", *paths).stdout:
        _no_hook_changes()  # a rerun still stops on a file an earlier hook left
        print("release_prep_write: the prep is already committed")
        return 0
    _git("add", "--", *paths)
    if rp.main(["check", version, "--base", base]):  # the scope leg now reads the index
        return 1
    # The pathspec form leaves staged task files under .dev/tasks/ staged and out of the commit.
    _git("commit", "-m", rp.TITLE_PREFIX + version, "--", *paths, show=True)
    _no_hook_changes()
    print("release_prep_write: prep commit made")
    return 0


def _docs_paths() -> tuple[list[str], list[str]]:
    """The paths to commit and the paths to stage, read from `git status -z`, minus .dev/.
    A rename lists the new path, then the old one; the old one is already staged as removed,
    so only the commit takes it."""
    listing = _git("status", "--porcelain=v1", "-z", "--untracked-files=all")
    entries = listing.stdout.split(b"\0")
    commit, stage, i = [], [], 0
    while i < len(entries):
        entry = os.fsdecode(entries[i])
        i += 1
        if not entry:
            continue
        commit.append(entry[3:])
        stage.append(entry[3:])
        if entry[0] in "RC" or entry[1] in "RC":
            commit.append(os.fsdecode(entries[i]))
            i += 1
    return (
        [path for path in commit if path != ".dev" and not path.startswith(".dev/")],
        [path for path in stage if path != ".dev" and not path.startswith(".dev/")],
    )


def _no_hook_changes() -> None:
    """A commit that succeeded leaves no changed path outside .dev/; one left means a hook
    wrote files, which must stop the call and never reach the docs commit."""
    if _docs_paths()[0]:
        raise _GitError("a hook changed files after the commit; the commit stands")


def commit_docs(version: str, base: str) -> int:
    done = rp._docs_commit(base.removeprefix("origin/"), version)
    if done is None:
        return _fail("git log failed, so the state of the docs commit is unknown")
    if done:
        _no_hook_changes()
        print("release_prep_write: the docs commit already exists")
        return 0
    if _git(
        "diff", "--quiet", "HEAD", "--", *_prep_paths(version), ok=(0, 1)
    ).returncode:
        return _fail("the docs update changed a file prep owns; nothing was restored")
    commit_paths, stage_paths = _docs_paths()
    if not commit_paths:
        return _fail("the docs update wrote nothing to commit")
    _git("add", "--", *stage_paths)
    if rp.main(["check", version, "--base", base, "--docs"]):
        return 1
    _git("commit", "-m", rp.DOCS_TITLE_PREFIX + version, "--", *commit_paths, show=True)
    _no_hook_changes()
    print("release_prep_write: docs commit made")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="release_prep_write.py", description=__doc__.split("\n\n")[0]
    )
    sub = parser.add_subparsers(dest="call", required=True)
    sub.add_parser("edit").add_argument("version")
    for name in ("commit", "commit-docs"):
        call = sub.add_parser(name)
        call.add_argument("version")
        call.add_argument("--base", required=True)
    args = parser.parse_args(argv)
    if not rp._VERSION.fullmatch(args.version):
        parser.error(f"{args.version!r} is not N.N.N (no leading v)")
    if args.call == "edit":
        return edit(args.version)
    run = commit if args.call == "commit" else commit_docs
    try:
        return run(args.version, args.base)
    except _GitError as error:  # nothing is retried and no hook is skipped
        return _fail(str(error))


if __name__ == "__main__":
    sys.exit(main())
