#!/usr/bin/env python3
"""Measure archive formats for packed .dev data (issue 1442).

Usage:
    uv run python scripts/archive_format_bench.py <folder> [--archive NAME]
    uv run --no-project --with py7zr python scripts/archive_format_bench.py <folder>

<folder> holds ``.tgz`` archives and is only read. One archive (the smallest,
or ``--archive NAME``) has its regular files unpacked into a temporary directory
(links and other special members are skipped) and those files are rebuilt as ``.zip`` (deflate), ``.tgz`` and, when the Python package ``py7zr``
imports, as 7z solid and 7z non-solid. One row per format is printed: size, time
to read one named member, time to list all names, time to search every member
for a fixed string. The temporary directory is removed on exit.

py7zr packs everything written in one session into one solid block, so the
non-solid 7z archive is built with one append session per file. That build is
slow (about a minute for 800 files); only its read times are reported.
"""

from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import sys
import tarfile
import tempfile
import time
import zipfile
from pathlib import Path, PurePosixPath

NEEDLE = b"Acceptance criteria"
TOOLS = ("zip", "unzip", "7z", "7zz", "7za", "7zr")
BIG = 2**31  # per-member byte limit for py7zr's in-memory reader


def timed(call):
    start = time.perf_counter()
    result = call()
    return result, time.perf_counter() - start


def zip_ops(path: Path, member: str):
    def read():
        with zipfile.ZipFile(path) as z:
            return z.read(member)

    def names():
        with zipfile.ZipFile(path) as z:
            return z.namelist()

    def search():
        with zipfile.ZipFile(path) as z:
            return sum(NEEDLE in z.read(i) for i in z.infolist() if not i.is_dir())

    return read, names, search


def tgz_ops(path: Path, member: str):
    def read():
        with tarfile.open(path) as t:
            return t.extractfile(member).read()

    def names():
        with tarfile.open(path) as t:
            return t.getnames()

    def search():
        with tarfile.open(path) as t:
            return sum(NEEDLE in t.extractfile(m).read() for m in t if m.isfile())

    return read, names, search


def sevenzip_ops(path: Path, member: str):
    import py7zr
    from py7zr.io import BytesIOFactory

    def read():
        factory = BytesIOFactory(BIG)
        with py7zr.SevenZipFile(path) as a:
            a.extract(targets=[member], factory=factory)
        return factory.products[member].read()

    def names():
        with py7zr.SevenZipFile(path) as a:
            return a.getnames()

    def search():
        factory = BytesIOFactory(BIG)
        with py7zr.SevenZipFile(path) as a:
            a.extractall(factory=factory)
        return sum(NEEDLE in p.read() for p in factory.products.values())

    return read, names, search


def row(label: str, path: Path, ops, original: bytes, call: str) -> str:
    read, names, search = ops
    data, t_read = timed(read)
    if data != original:
        raise SystemExit(f"{label}: member read back differs from the original")
    listed, t_names = timed(names)
    hits, t_search = timed(search)
    return (
        f"{label:<14} size={path.stat().st_size:>10} bytes  "
        f"read_one={t_read:.4f}s  list_names={t_names:.4f}s ({len(listed)} names)  "
        f"search={t_search:.4f}s ({hits} hits)  VERIFIED: {call}"
    )


def safe_target(base, name):
    """Where a member lands under base, or None unless that is inside base.

    Checked piece for piece; no piece may end in a dot, space, tab or line end.
    """
    parts = PurePosixPath(name).parts
    target = base.joinpath(*parts)
    try:
        rel = target.relative_to(base).parts
    except ValueError:
        return None
    # shortcut: device names (CON, NUL), a:b streams, letter case and 8.3 names
    # are not checked, add them if this ever runs on Windows
    ends_clean = all(p == p.rstrip(". \t\r\n") for p in parts)  # Windows may trim
    return target if parts and rel == parts and ends_clean else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", type=Path, help="folder holding .tgz archives")
    parser.add_argument("--archive", help="archive file name (default: smallest)")
    args = parser.parse_args(argv)

    archives = sorted(args.folder.glob("*.tgz"), key=lambda p: p.stat().st_size)
    if args.archive:
        archives = [p for p in archives if p.name == args.archive]
    if not archives:
        print(f"no .tgz archive found in {args.folder}", file=sys.stderr)
        return 2
    source = archives[0]
    has_py7zr = importlib.util.find_spec("py7zr") is not None

    with tempfile.TemporaryDirectory(prefix="archive-bench-") as tmp:
        work = Path(tmp)
        files_dir = work / "files"
        files_dir.mkdir()
        with tarfile.open(source) as t:
            # regular files only, written by hand: extractall(filter=) needs 3.10.12
            for m in t:
                if not m.isfile():
                    continue  # directories (a "./" entry too), links, devices
                target = safe_target(files_dir, m.name)
                if target is None:
                    print(f"{source}: unsafe member name {m.name!r}", file=sys.stderr)
                    return 2
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(t.extractfile(m).read())
                # the rebuilt archives store time and mode: keep sizes repeatable
                os.utime(target, (m.mtime, m.mtime))
                os.chmod(target, m.mode & 0o755 | 0o600)
        files = sorted(p for p in files_dir.rglob("*") if p.is_file())
        if not files:
            print(f"{source} holds no regular file", file=sys.stderr)
            return 2
        rel = [p.relative_to(files_dir).as_posix() for p in files]
        member = rel[-1]  # last in sorted order: the worst case for a solid archive
        original = files[-1].read_bytes()

        print(f"source archive: {source} ({len(files)} files)")
        print(
            f"member read: {member} ({len(original)} bytes); search string: {NEEDLE!r}"
        )

        zip_path = work / "bench.zip"
        # strict_timestamps=False: a tar member may carry a date before 1980
        with zipfile.ZipFile(
            zip_path, "w", zipfile.ZIP_DEFLATED, strict_timestamps=False
        ) as z:
            for p, name in zip(files, rel):
                z.write(p, name)
        print(
            row(
                "zip (deflate)",
                zip_path,
                zip_ops(zip_path, member),
                original,
                "python zipfile, ZIP_DEFLATED",
            )
        )

        tgz_path = work / "bench.tgz"
        with tarfile.open(tgz_path, "w:gz") as t:
            for p, name in zip(files, rel):
                t.add(p, name)
        print(
            row(
                "tgz",
                tgz_path,
                tgz_ops(tgz_path, member),
                original,
                "python tarfile, w:gz",
            )
        )

        if not has_py7zr:
            print("7z non-solid   not run: py7zr not importable")
            print("7z solid       not run: py7zr not importable")
        else:
            import py7zr

            solid = work / "solid.7z"
            with py7zr.SevenZipFile(solid, "w") as a:
                for p, name in zip(files, rel):
                    a.write(p, name)
            # One append session per file gives each file its own compressed
            # block, which is what non-solid means. Slow to build, read as usual.
            nonsolid = work / "nonsolid.7z"
            mode = "w"
            for p, name in zip(files, rel):
                with py7zr.SevenZipFile(nonsolid, mode) as a:
                    a.write(p, name)
                mode = "a"
            print(
                row(
                    "7z non-solid",
                    nonsolid,
                    sevenzip_ops(nonsolid, member),
                    original,
                    "written by py7zr, one append per file; read by py7zr",
                )
            )
            print(
                row(
                    "7z solid",
                    solid,
                    sevenzip_ops(solid, member),
                    original,
                    "written and read by py7zr (SevenZipFile)",
                )
            )

    on_path = ", ".join(f"{t}={'yes' if shutil.which(t) else 'no'}" for t in TOOLS)
    print(
        f"tools: on PATH: {on_path}; python imports: zipfile=yes, "
        f"py7zr={'yes' if has_py7zr else 'no'}"
    )
    print(
        "The archive workflow can rely on the standard library alone: "
        "zipfile writes, lists, reads one member and searches a .zip "
        "with no extra program or package."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
