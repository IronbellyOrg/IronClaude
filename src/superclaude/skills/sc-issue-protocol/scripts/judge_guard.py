#!/usr/bin/env python3
"""Detect files a judging agent changed outside its one output file (issue 963).

The Wave 1b judging agents hold the Write tool, and Write cannot be limited to one
path. The prompt tells a judge to write only ``<D>/related-issues.md``; this script
checks it after the fact, inside the checkout.

    judge_guard.py snapshot --out <file>
    judge_guard.py check --before <file> --allowed <path>

``snapshot`` records a digest of every changed or untracked file of the checkout (the
files the repository's status lists). ``check`` takes the same snapshot again and
lists every path whose digest differs from the earlier one, other than ``--allowed``
and the ``--before`` file itself. It prints one line: ``judge guard: ok`` (exit 0) or
``judge guard: changed outside <allowed>: <paths>`` (exit 1). Exit 2 means the
checkout could not be read.

This is a detective check, not a prevention: it sees changes to files of the
checkout only, and a file that was rewritten with identical content is not a change.
Standard library only; it runs read-only git commands and never prints file text.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

MAX_LISTED = 20


def _git(*args: str) -> bytes:
    done = subprocess.run(["git", *args], capture_output=True, check=False, timeout=60)
    if done.returncode != 0:
        raise OSError(done.stderr.decode("utf-8", "replace").strip() or "git failed")
    return done.stdout


def changed_paths(root: Path) -> list[str]:
    """Paths the status lists (both sides of a rename), relative to the root."""
    raw = _git(
        "-C", str(root), "status", "--porcelain=v1", "-z", "--untracked-files=all"
    )
    entries = raw.split(b"\0")
    paths: list[str] = []
    i = 0
    while i < len(entries):
        entry = entries[i]
        i += 1
        if len(entry) < 4:
            continue
        status, path = entry[:2].decode("ascii", "replace"), entry[3:]
        paths.append(path.decode("utf-8", "surrogateescape"))
        if "R" in status or "C" in status:
            if i < len(entries) and entries[i]:
                paths.append(entries[i].decode("utf-8", "surrogateescape"))
            i += 1
    return sorted(set(paths))


def digest(path: Path) -> str:
    if not path.is_file():
        return "absent"
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def take_snapshot(root: Path) -> dict[str, str]:
    return {p: digest(root / p) for p in changed_paths(root)}


def toplevel() -> Path:
    return Path(_git("rev-parse", "--show-toplevel").decode().strip())


def _relative(path: str, root: Path) -> str:
    candidate = Path(path)
    if candidate.is_absolute():
        try:
            candidate = candidate.resolve().relative_to(root.resolve())
        except ValueError:  # outside the checkout: never in the snapshot
            return candidate.as_posix()
    return candidate.as_posix()


def differences(
    before: dict[str, str], after: dict[str, str], allowed: set[str]
) -> list[str]:
    names = set(before) | set(after)
    return sorted(
        n
        for n in names
        if n not in allowed and before.get(n, "clean") != after.get(n, "clean")
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    snap = sub.add_parser("snapshot")
    snap.add_argument("--out", required=True)
    check = sub.add_parser("check")
    check.add_argument("--before", required=True)
    check.add_argument("--allowed", required=True)
    args = parser.parse_args(argv)
    try:
        root = toplevel()
        if args.command == "snapshot":
            Path(args.out).write_text(
                json.dumps(take_snapshot(root), sort_keys=True), encoding="utf-8"
            )
            print("judge guard: snapshot taken")
            return 0
        before = json.loads(Path(args.before).read_text(encoding="utf-8"))
        allowed = _relative(args.allowed, root)
        exempt = {allowed, _relative(args.before, root)}
        bad = differences(before, take_snapshot(root), exempt)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f"judge guard: could not read the checkout ({type(exc).__name__})")
        return 2
    if not bad:
        print("judge guard: ok")
        return 0
    shown = ", ".join(bad[:MAX_LISTED]) + (" ..." if len(bad) > MAX_LISTED else "")
    print(f"judge guard: changed outside {allowed}: {shown}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
