"""Plan and pack old ``.dev`` items into weekly ``.zip`` parts (issue 1442, part 01).

An item is a direct child folder of the source folder. A part is written, flushed to
disk, read back, named and indexed, and the index is flushed too, before any original is
removed; nothing is overwritten.
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import zipfile
import zlib
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

from superclaude.cli.engine.atomic import fsync_dir, fsync_file
from superclaude.cli.evidence.secrets import sanitize

ARCHIVE_DIR = ".dev/tasks/done-archive"
SPOOL_DIR = ".dev/evidence/dev-archive"  # ignored: full lists go here
PROTECTED = (".dev/tasks/to-do", ARCHIVE_DIR)
PART_LIMIT = 95_000_000  # uncompressed bytes of the items of one part
HARD_LIMIT = 100_000_000  # bytes of a closed part
# Same limits as LINE_LIMIT and BYTE_LIMIT of the sc-git-protocol evidence guard.
INDEX_LINES = 1000
INDEX_BYTES = 200_000
INDEX_HEAD = "item\tpart\tpart_sha256\titem_digest\tfiles\tbytes\tage_date\n"
TMP_SUFFIX = ".zip.part"  # never read as an archive

KEEP_SOURCES = ("tests", "scripts", "src/superclaude/hooks", ".pre-commit-config.yaml")
# Paths built from pieces and folders scanned by wildcard, which the string scan of
# keep_list() cannot see. Each entry: (path or wildcard pattern, file:line that needs it).
# The scan at tests/audit/test_invariant_preservation_NFR_6_through_10.py:280 needs only
# some package with each canonical subfolder; packages in to-do (never packed) give all
# five today and no finished package holds four of them, so it gets no entry here.
EXTRA_KEEP: list[tuple[str, str]] = [
    (".dev/reflect/pre-*", "scripts/reflect_verdict_replay.py:92"),
    (".dev/reflect/pre-*", "tests/review/test_review_manifest.py:175"),
    (".dev/reflect/pre-*", "scripts/reflect_shadow_exit.py:209"),
    (".dev/reflect/pre-*", "scripts/reflect_cluster_pairs.py:144"),
    (".dev/reflect/pre-*", "scripts/reflect_stage0a_replay.py:436"),
    (".dev/releases/current/cliEval/artifacts", "tests/cli/eval/test_eval_run.py:111"),
    (
        ".dev/releases/current/cliEval/evidence/T06.11",
        "tests/cli/eval/test_validation_commands.py:28",
    ),
    (
        ".dev/eval-workspaces/sc-reflect/grader.py",
        "tests/cli/reflect/test_grader_yaml_root.py:22",
    ),
    (
        ".dev/designs/spec-task-eval-framework/SPEC-AND-CONTEXT.md",
        "tests/cli/reflect/test_panel_slots.py:30",
    ),
    (".dev/estimation", "tests/cli/test_estimate_registered.py:14"),
    (".dev/issues/923/rescore", "tests/complexity_facts/test_rescore_scripts.py:22"),
    (".dev/issues/838/issue-summary.md", "tests/org_rulesets/test_page.py:13"),
    (
        ".dev/tasks/done/TASK-WF-issueSummary-20261203-232113/artifacts",
        "tests/docs/test_branch_protection_rulesets.py:126",
    ),
    (
        ".dev/launch-level-observations/evidence",
        "tests/hooks/test_launch_level_observations.py:31",
    ),
    (
        ".dev/brainstorms/20261222-issue-1456-solved-issue-registry/design-spec.md",
        "tests/skills/test_issue_precedent.py:2405",
    ),
    (".dev/sweeps", "tests/lifecycle/conftest.py:744"),
]

_DEV_STRING = re.compile(r"(?<![A-Za-z0-9_.-])(\\?)\.dev/((?:[A-Za-z0-9._/-]|\\)*)")


class Refused(Exception):
    """The run was refused before anything was read or written."""


class PackError(Exception):
    """A step of the pack order failed; no original of that part was removed."""

    result: PackResult | None = None  # what the run had done when it stopped


@dataclass
class Item:
    path: str
    age_date: str | None = None
    week: str | None = None
    files: int = 0
    bytes: int = 0
    digest: str = ""
    status: str = "pack"  # pack | packed | skip | young
    reason: str = ""
    part: str = ""  # for status packed: the part that holds it
    needs_row: bool = False  # packed, but the index row is still missing
    paths: list[str] = field(default_factory=list)


@dataclass
class Plan:
    folder: str
    age_days: int
    items: list[Item]
    not_folders: list[str]


@dataclass
class PackResult:
    plan: Plan
    parts: list[tuple[str, str, int]] = field(
        default_factory=list
    )  # name, sha256, bytes
    packed: list[str] = field(default_factory=list)
    finished: list[str] = field(default_factory=list)  # already packed, now removed
    not_on_list: list[str] = field(default_factory=list)
    changed: list[str] = field(default_factory=list)  # since the dry run
    removed: list[str] = field(default_factory=list)  # exact file paths removed
    written: list[str] = field(default_factory=list)  # parts and indexes to stage
    leftovers: list[str] = field(default_factory=list)  # temporary parts deleted


def git(root: Path, *args: str, ok: tuple[int, ...] = (0,)) -> str:
    done = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=False
    )
    if done.returncode not in ok:
        raise RuntimeError(f"git {' '.join(args)}: {done.stderr.strip()}")
    return done.stdout


def dev_checkout(root: Path) -> Path | None:
    """``.dev`` when it is its own git repository (a fetched submodule), else None."""
    dev = root / ".dev"
    return dev if (dev / ".git").exists() else None


def in_repo(root: Path, path: str) -> tuple[Path, str]:
    """The repository that holds ``path``, and the path relative to it.

    Paths are printed, listed and archived as ``.dev/...`` wherever git holds them.
    """
    dev = dev_checkout(root)
    if dev and (path == ".dev" or path.startswith(".dev/")):
        return dev, path[len(".dev/") :] or "."
    return root, path


def unfetched_dev(root: Path) -> bool:
    """True when HEAD's index records ``.dev`` as a submodule that is not fetched."""
    if dev_checkout(root):
        return False
    listing = git(root, "ls-files", "-s", "-z", "--", ".dev").split("\0")
    return any(e.startswith("160000 ") and e.endswith("\t.dev") for e in listing)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


class _Sink:
    def write(self, data: bytes) -> int:
        return len(data)


def secret_hit(path: Path) -> bool:
    """True when the redactor would change the file's bytes (the secret-hit rule)."""
    with path.open("rb") as handle:
        return sanitize(handle, _Sink()).sha256 != sha256_file(path)  # type: ignore[arg-type]


def week_of(day: date) -> str:
    year, week, _ = day.isocalendar()
    return f"{year}-W{week:02d}"


def _lit(path: str) -> str:
    """The path as a pathspec that git never reads as a pattern."""
    return f":(literal){path}"


def age_date(root: Path, path: str) -> str | None:
    """Committer date of the earliest commit that added a file at ``path``."""
    root, path = in_repo(root, path)
    lines = git(
        root, "log", "--diff-filter=A", "--format=%cI", "--", _lit(path)
    ).split()
    return lines[-1] if lines else None


def resolve_source(root: Path, folder: str) -> str:
    """Repository-relative source folder, or Refused."""
    root = root.resolve()
    given = Path(folder) if os.path.isabs(folder) else root / folder
    if given.is_symlink():
        raise Refused(f"{folder}: the source folder is a symbolic link")
    real = given.resolve()
    dev = root / ".dev"
    if dev not in real.parents:
        raise Refused(f"{folder}: the source folder is not inside .dev/")
    if not real.is_dir():
        raise Refused(f"{folder}: not a folder")
    for name in PROTECTED:
        guard = root / name
        if real == guard or guard in real.parents or real in guard.parents:
            raise Refused(f"{folder}: {name} is never packed")
    return real.relative_to(root).as_posix()


# ------------------------------------------------------------------ keep list


def collected_strings(root: Path) -> list[tuple[str, str]]:
    """(``.dev/...`` string, file:line) for every such string in tests, scripts and hooks."""
    # Exit 1 is "no match"; anything above is a failed search and must not read as empty.
    out = git(
        root,
        "grep",
        "--no-color",
        "-n",
        "-I",
        "-F",
        "-e",
        ".dev/",
        "--",
        *KEEP_SOURCES,
        ok=(0, 1),
    )
    found = []
    for line in out.splitlines():
        name, number, text = line.split(":", 2)
        for match in _DEV_STRING.finditer(text):
            rest = match.group(2)
            if match.group(1):  # regular-expression form: drop the backslashes
                rest = rest.replace("\\", "")
            else:
                rest = rest.split("\\", 1)[0]
            rest = rest.rstrip("./")
            if rest:
                found.append((f".dev/{rest}", f"{name}:{number}"))
    return found


def _parts_match(pattern: str, path: str) -> bool:
    """True when ``pattern`` names ``path``, a folder that holds it, or a path inside it."""
    want, have = PurePosixPath(pattern).parts, PurePosixPath(path).parts
    return all(fnmatchcase(h, w) for w, h in zip(want, have))


class KeepList:
    """What tests, scripts and hooks read under ``.dev``."""

    def __init__(self, root: Path):
        self.strings = collected_strings(root)

    def item(self, path: str) -> str | None:
        """file:line that keeps the item ``path``, or None."""
        for text, where in self.strings:
            if text == path or text.startswith(path + "/"):
                return where
        for pattern, where in EXTRA_KEEP:
            if _parts_match(pattern, path):
                return where
        return None


# ------------------------------------------------------------------ index and parts


def archive_dir(root: Path) -> Path:
    return root / ARCHIVE_DIR


def _refuse_linked_archive(root: Path) -> None:
    """A link could send an archive or an index row outside the repository."""
    folder = archive_dir(root)
    if folder.resolve() != root.resolve() / ARCHIVE_DIR:
        raise Refused(f"{ARCHIVE_DIR} is, or is below, a symbolic link")
    for index in folder.glob("*.index.tsv"):
        if index.is_symlink():
            raise Refused(
                f"{index.name} is a symbolic link; nothing was read or written"
            )


def write_output(root: Path, target: Path, text: str, errors: str = "strict") -> None:
    """Write a list file, never through a symbolic link a checkout may hold."""
    base, full = Path(os.path.abspath(root)), Path(os.path.abspath(target))
    linked = [full]
    if full.is_relative_to(base):
        linked += [p for p in full.parents if p != base and p.is_relative_to(base)]
    if any(p.is_symlink() for p in linked):
        raise Refused(f"{target}: a symbolic link is on the way; nothing was written")
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC | os.O_NOFOLLOW
    with os.fdopen(
        os.open(full, flags, 0o666), "w", encoding="utf-8", errors=errors
    ) as out:
        out.write(text)


def index_rows(root: Path) -> dict[str, list[str]]:
    """Item path -> its latest index row (as fields)."""
    rows: dict[str, list[str]] = {}
    _refuse_linked_archive(
        root
    )  # before reading: a link may lead to another tree or a device
    for index in sorted(archive_dir(root).glob("*.index.tsv")):
        for line in index.read_text(encoding="utf-8").splitlines()[1:]:
            cells = line.split("\t")
            if len(cells) == 7:
                rows[cells[0]] = cells
    return rows


def _zip_parts(root: Path) -> list[Path]:
    return sorted(archive_dir(root).glob("*.zip"))


def _members_under(root: Path, item: str) -> dict[str, list[str]]:
    """Part name -> member names under ``item/``, for every .zip part."""
    found = {}
    for part in _zip_parts(root):
        with zipfile.ZipFile(part) as archive:
            names = [n for n in archive.namelist() if n.startswith(item + "/")]
        if names:
            found[part.name] = names
    return found


def _executable(info: zipfile.ZipInfo) -> bool:
    return bool((info.external_attr >> 16) & 0o111)


def verify_members(root: Path, part: Path, paths: list[str]) -> None:
    """Read every member of ``paths`` back and compare it with the original."""
    try:
        with zipfile.ZipFile(part) as archive:
            for name in paths:
                original = root / name
                try:
                    info = archive.getinfo(name)
                    digest = hashlib.sha256()
                    with archive.open(info) as handle:
                        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                            digest.update(chunk)
                except (
                    KeyError,
                    zipfile.BadZipFile,
                    zlib.error,
                    OSError,
                    EOFError,
                ) as error:
                    raise PackError(f"{part.name}: member {name}: {error}") from error
                same = (
                    info.file_size == original.stat().st_size
                    and digest.hexdigest() == sha256_file(original)
                    and _executable(info) == bool(original.stat().st_mode & 0o100)
                )
                if not same:
                    raise PackError(
                        f"{part.name}: member {name} differs from the original"
                    )
    except zipfile.BadZipFile as error:
        raise PackError(
            f"{part.name}: member {paths[0] if paths else '?'}: {error}"
        ) from error


def write_part(root: Path, target: Path, paths: list[str]) -> None:
    name = "?"
    try:
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for name in paths:
                source = root / name
                info = zipfile.ZipInfo(name)  # fixed 1980 time: same bytes
                info.compress_type = zipfile.ZIP_DEFLATED
                info.external_attr = (source.stat().st_mode & 0xFFFF) << 16
                with (
                    source.open("rb") as src,
                    archive.open(info, "w", force_zip64=True) as dst,
                ):
                    shutil.copyfileobj(src, dst, 1024 * 1024)
    except OSError as error:  # a full disk also fails when the part is closed
        raise PackError(f"{target.name}: member {name} not written: {error}") from error


def _numbers(root: Path, week: str, suffix: str) -> list[int]:
    """The numbers in use among ``<week><suffix>`` and ``<week>-<n><suffix>``."""
    found = []
    for path in archive_dir(root).glob(f"{week}*{suffix}"):
        stem = path.name[: -len(suffix)]
        if stem == week:
            found.append(1)
        elif stem.startswith(week + "-") and stem[len(week) + 1 :].isdigit():
            found.append(int(stem[len(week) + 1 :]))
    return found


def _numbered(week: str, number: int, suffix: str) -> str:
    return f"{week}{suffix}" if number == 1 else f"{week}-{number}{suffix}"


def _next_part(root: Path, week: str) -> Path:
    """The next unused part name of ``week``; an existing part is never reused."""
    used = _numbers(root, week, ".zip") + _numbers(root, week, TMP_SUFFIX)
    return archive_dir(root) / _numbered(week, max(used, default=0) + 1, ".zip")


def _index_for(root: Path, week: str, row: str) -> Path:
    """The index file of ``week`` that can take ``row`` and stay inside both limits."""
    number = max(_numbers(root, week, ".index.tsv"), default=1)
    index = archive_dir(root) / _numbered(week, number, ".index.tsv")
    if not index.exists():
        return index
    text = index.read_bytes()
    fits = (
        text.count(b"\n") + 1 < INDEX_LINES
        and len(text) + len(row.encode()) <= INDEX_BYTES
    )
    return (
        index if fits else archive_dir(root) / _numbered(week, number + 1, ".index.tsv")
    )


def append_rows(root: Path, week: str, rows: list[str]) -> list[Path]:
    """Append rows to the per-week index; existing rows are never touched."""
    used = []
    for row in rows:
        index = _index_for(root, week, row)
        if not index.exists():
            index.write_text(INDEX_HEAD, encoding="utf-8")
        with index.open("a", encoding="utf-8") as handle:
            handle.write(row)
        if index not in used:
            used.append(index)
    return used


def find_rows(root: Path, rows: list[str]) -> None:
    """Re-read the indexes and find every row, or PackError naming the row."""
    lines = set()
    for index in archive_dir(root).glob("*.index.tsv"):
        lines.update(index.read_text(encoding="utf-8").splitlines())
    for row in rows:
        if row.rstrip("\n") not in lines:
            raise PackError(
                f"index row not found after writing: {row.split(chr(9))[0]}"
            )


def _flush_archive(root: Path, part: str) -> None:
    """Flush a part, the indexes and their folders, or PackError naming the part."""
    folder = archive_dir(root)
    try:
        for file in (folder / part, *folder.glob("*.index.tsv")):
            fsync_file(file)
        fsync_dir(folder)
        fsync_dir(folder.parent)  # the archive folder itself may be new
    except OSError as error:
        raise PackError(f"{part}: not flushed to disk: {error}") from error


def remove_originals(root: Path, item: Item) -> list[str]:
    for name in item.paths:
        (root / name).unlink()
    for folder, _dirs, _files in os.walk(root / item.path, topdown=False):
        os.rmdir(folder)
    return list(item.paths)


def _row(item: Item, part: str, part_sha: str) -> str:
    cells = (
        item.path,
        part,
        part_sha,
        item.digest,
        item.files,
        item.bytes,
        item.age_date,
    )
    return "\t".join(str(c) for c in cells) + "\n"


# ------------------------------------------------------------------ plan


def _tracked(root: Path, path: str) -> list[tuple[str, str]]:
    """(mode, path) of the tracked files under ``path``."""
    repo, inner = in_repo(root, path)
    lead = path[: len(path) - len(inner)]  # ".dev/" inside the submodule
    out = git(repo, "ls-files", "-s", "-z", "--", _lit(inner))
    files = []
    for entry in out.split("\0"):
        if entry:
            meta, name = entry.split("\t", 1)
            files.append((meta.split()[0], lead + name))
    return files


def _differs_from_index(root: Path, path: str) -> bool:
    """True when a tracked file under ``path`` is gone or has other content than the index.

    ``diff-files`` also lists files whose times alone changed, so each one is hashed.
    """
    root, path = in_repo(root, path)
    names = [
        n
        for n in git(root, "diff-files", "--name-only", "-z", "--", _lit(path)).split(
            "\0"
        )
        if n
    ]
    for name in names:
        if not (root / name).is_file():
            return True
        mode, staged = git(root, "ls-files", "-s", "--", _lit(name)).split()[:2]
        if git(root, "hash-object", "--", name).strip() != staged:
            return True
        if mode != ("100755" if (root / name).stat().st_mode & 0o100 else "100644"):
            return True
    return False


def _skip_reason(
    root: Path, item: Item, tracked: list[tuple[str, str]], limit: int
) -> str:
    path = item.path
    if any(c in name for name in (path, *item.paths) for c in "\t\n\r"):
        return "a name holds a tab or a line break"  # it would break a row
    if any(
        part != part.rstrip(". ") for name in item.paths for part in name.split("/")
    ):
        return "a name ends in a dot or a space"  # restore would refuse the item
    repo, inner = in_repo(root, path)
    others = ("ls-files", "-o", "--exclude-standard", "-z", "--", _lit(inner))
    if git(repo, *others):
        return "holds a file git does not track"
    if git(repo, "ls-files", "-o", "-i", "--exclude-standard", "-z", "--", _lit(inner)):
        return "holds an ignored file"
    if _differs_from_index(root, path):
        return "holds a tracked file that differs from the index"
    for folder, dirs, files in os.walk(root / path):
        for name in dirs + files:
            entry = Path(folder, name)
            if entry.is_symlink() or not (entry.is_dir() or entry.is_file()):
                return "holds a symbolic link or another entry that is not a regular file or folder"
    if any(mode not in ("100644", "100755") for mode, _ in tracked):
        return "holds a symbolic link or another entry that is not a regular file or folder"
    if item.bytes > limit:
        return "larger than one part"
    return ""


def _measure(root: Path, item: Item, tracked: list[tuple[str, str]]) -> None:
    lines = []
    for mode, name in tracked:
        file = root / name
        if file.is_file() and not file.is_symlink():
            item.bytes += file.stat().st_size
            lines.append(f"{sha256_file(file)} {mode} {name}")
    item.files = len(tracked)
    item.paths = [name for _, name in tracked]
    item.digest = hashlib.sha256("\n".join(sorted(lines)).encode()).hexdigest()


def _already_packed(root: Path, item: Item, rows: dict[str, list[str]]) -> None:
    """Apply the rerun rule to an item that has an index row or members in a part."""
    row = rows.get(item.path)
    if row:
        part = archive_dir(root) / row[1]
        ok = row[3] == item.digest and part.is_file() and sha256_file(part) == row[2]
        if ok:
            try:
                verify_members(root, part, item.paths)
            except PackError:
                ok = False
        item.status, item.part = ("packed", row[1]) if ok else ("skip", "")
        item.reason = "" if ok else "already indexed with other content"
        return
    held = _members_under(root, item.path)
    if not held:
        return
    item.status, item.reason = "skip", "in a part without an index row"
    if len(held) == 1:
        ((name, members),) = held.items()
        if sorted(members) == sorted(item.paths):
            try:
                verify_members(root, archive_dir(root) / name, item.paths)
            except PackError:
                return
            item.status, item.reason, item.part, item.needs_row = (
                "packed",
                "",
                name,
                True,
            )


def plan(
    root: Path,
    folder: str,
    age_days: int,
    *,
    today: date | None = None,
    part_limit: int = PART_LIMIT,
    list_out: Path | None = None,
) -> Plan:
    """Every item of ``folder`` with what a pack would do; changes nothing.

    Only ``list_out``, when given, is written: the exact list of the dry run.
    """
    root = root.resolve()
    source = resolve_source(root, folder)
    cutoff = (today or datetime.now(timezone.utc).date()) - timedelta(days=age_days)
    keep, rows = KeepList(root), index_rows(root)
    items, not_folders = [], []
    for child in sorted((root / source).iterdir()):
        path = f"{source}/{child.name}"
        if child.is_symlink() or not child.is_dir():
            not_folders.append(path)
            continue
        item = Item(path)
        tracked = _tracked(root, path)
        _measure(root, item, tracked)
        item.age_date = age_date(root, path)
        if item.age_date is None:
            item.status, item.reason = "young", "no commit added a file at this path"
        else:
            day = datetime.fromisoformat(item.age_date.replace("Z", "+00:00")).date()
            item.week = week_of(day)
            if day > cutoff:
                item.status, item.reason = "young", f"younger than {age_days} days"
        if item.status == "pack":
            reason = _skip_reason(root, item, tracked, part_limit)
            if not reason:
                where = keep.item(path)
                reason = f"on the keep list ({where})" if where else ""
            if not reason and any(secret_hit(root / name) for name in item.paths):
                reason = "a file has a secret hit"
            if reason:
                item.status, item.reason = "skip", reason
            else:
                _already_packed(root, item, rows)
        items.append(item)
    result = Plan(source, age_days, items, not_folders)
    if list_out is not None:
        write_list(root, result, list_out)
    return result


# ------------------------------------------------------------------ list file


def write_list(root: Path, result: Plan, target: Path) -> None:
    """The exact list of a dry run: a first line, then one row per item to pack."""
    head = git(in_repo(root, ".dev")[0], "rev-parse", "HEAD").strip()
    lines = [f"pack\t{result.folder}\t{result.age_days}\t{head}\n"]
    for item in result.items:
        if item.status in ("pack", "packed"):
            cells = (
                item.path,
                item.age_date,
                item.week,
                item.files,
                item.bytes,
                item.digest,
            )
            lines.append("\t".join(str(c) for c in cells) + "\n")
    target.parent.mkdir(parents=True, exist_ok=True)
    write_output(root, target, "".join(lines))


def read_list(
    target: Path | None,
    expected: str | None,
    kind: str,
    cells: int,
    head_cells: int = 4,
) -> tuple[list[str], list[list[str]]]:
    """(first-line fields, rows) of a list file whose sha256 is ``expected``, or Refused."""
    if target is None or not expected:
        raise Refused(
            "a real run needs the list file of its dry run and that file's sha256"
        )
    if not target.is_file():
        raise Refused(f"{target}: no such list file")
    if sha256_file(target) != expected.lower():
        raise Refused(
            f"{target}: the sha256 of the list file differs from the one given"
        )
    lines = target.read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t") if lines else []
    if len(head) != head_cells or head[0] != kind:
        raise Refused(f"{target}: not a list file of kind {kind}")
    rows = [line.split("\t") for line in lines[1:] if line]
    if any(len(row) != cells for row in rows):
        raise Refused(f"{target}: a row does not have {cells} fields")
    return head, rows


# ------------------------------------------------------------------ pack


def _groups(items: list[Item], limit: int) -> list[tuple[str, list[Item]]]:
    """(week, items of one part): an item is never split, a part stays at or under limit."""
    parts: list[tuple[str, list[Item]]] = []
    for item in sorted(items, key=lambda i: (i.week, i.path)):
        if parts and parts[-1][0] == item.week:
            if sum(i.bytes for i in parts[-1][1]) + item.bytes <= limit:
                parts[-1][1].append(item)
                continue
        parts.append((item.week or "", [item]))
    return parts


def _pack_part(
    root: Path, week: str, items: list[Item], remove: bool, result: PackResult
) -> None:
    final = _next_part(root, week)
    temp = final.with_name(final.name[:-4] + TMP_SUFFIX)
    paths = [name for item in items for name in item.paths]
    try:
        write_part(root, temp, paths)
        # before the part gets its name: a failed flush publishes nothing
        fsync_file(temp)
        verify_members(root, temp, paths)
        if temp.stat().st_size > HARD_LIMIT:
            raise PackError(
                f"{final.name}: the closed part is larger than {HARD_LIMIT} bytes"
            )
        os.link(temp, final)  # fails when the final name exists
    except Exception as error:  # whatever failed, the half-written part goes
        temp.unlink(missing_ok=True)
        if isinstance(error, PackError):  # it already names the member
            raise
        raise PackError(
            f"{final.name}: not written, row {items[0].path}: {error}"
        ) from error
    temp.unlink()
    part_sha = sha256_file(final)
    result.parts.append((final.name, part_sha, final.stat().st_size))
    result.written.append(f"{ARCHIVE_DIR}/{final.name}")
    rows = [_row(item, final.name, part_sha) for item in items]
    try:
        used = append_rows(root, week, rows)
    except OSError as error:
        raise PackError(f"index row not written: {items[0].path}: {error}") from error
    find_rows(root, rows)
    for index in used:
        _add(result.written, f"{ARCHIVE_DIR}/{index.name}")
    _flush_archive(root, final.name)
    for item in items:
        result.packed.append(item.path)
        if remove:
            result.removed += remove_originals(root, item)


def _add(paths: list[str], path: str) -> None:
    if path not in paths:
        paths.append(path)


def _finish(root: Path, item: Item, remove: bool, result: PackResult) -> None:
    """An item that an earlier run packed: add a missing row, then remove if asked."""
    part = archive_dir(root) / item.part
    if item.needs_row:
        row = _row(item, item.part, sha256_file(part))
        try:
            used = append_rows(root, item.week or "", [row])
        except OSError as error:
            raise PackError(f"index row not written: {item.path}: {error}") from error
        find_rows(root, [row])
        for index in used:
            _add(result.written, f"{ARCHIVE_DIR}/{index.name}")
    if remove or item.needs_row:  # an earlier run may have stopped before its flush
        _flush_archive(root, item.part)
    if remove:
        result.removed += remove_originals(root, item)
        result.finished.append(item.path)
        # The part and index of an item whose originals this run removes are staged too.
        _add(result.written, f"{ARCHIVE_DIR}/{item.part}")
        for index in archive_dir(root).glob("*.index.tsv"):
            if any(
                row.startswith(item.path + "\t")
                for row in index.read_text().splitlines()
            ):
                _add(result.written, f"{ARCHIVE_DIR}/{index.name}")


def pack(
    root: Path,
    folder: str,
    age_days: int,
    *,
    write: bool = False,
    remove: bool = False,
    list_file: Path | None = None,
    list_sha256: str | None = None,
    today: date | None = None,
    part_limit: int = PART_LIMIT,
) -> PackResult:
    """Pack the listed items of ``folder``. Without ``write`` this is ``plan``.

    A real run packs an item only when the list file of the dry run has a row for it,
    the row's digest is the item's digest now, and the item passes every skip rule now.
    An item that would be packed now and has no row is reported as not on the list; an
    item with a row that has another digest now, or that a rule now stops, is reported
    as changed since the dry run. Neither is touched.
    """
    root = root.resolve()
    if not write:
        return PackResult(
            plan(root, folder, age_days, today=today, part_limit=part_limit)
        )
    source = resolve_source(root, folder)
    head, rows = read_list(list_file, list_sha256, "pack", 6)
    if head[1:3] != [source, str(age_days)]:
        raise Refused(
            f"the list file is for {head[1]} at {head[2]} days, "
            f"not for {source} at {age_days} days"
        )
    listed = {row[0]: row[5] for row in rows}
    result = PackResult(
        plan(root, folder, age_days, today=today, part_limit=part_limit)
    )
    _refuse_linked_archive(root)
    archive_dir(root).mkdir(parents=True, exist_ok=True)
    for stale in sorted(archive_dir(root).glob("*" + TMP_SUFFIX)):
        stale.unlink()
        result.leftovers.append(stale.name)
    todo = []
    try:
        for item in result.plan.items:
            digest = listed.get(item.path)
            if item.status not in ("pack", "packed"):
                if digest is not None:
                    result.changed.append(item.path)
            elif digest is None:
                result.not_on_list.append(item.path)
            elif digest != item.digest:
                result.changed.append(item.path)
            elif item.status == "packed":
                _finish(root, item, remove, result)
            else:
                todo.append(item)
        for week, items in _groups(todo, part_limit):
            _pack_part(root, week, items, remove, result)
    except PackError as error:
        error.result = result  # the caller still stages what earlier parts changed
        raise
    return result


# ------------------------------------------------------------------ staging


def changed_paths(result: PackResult) -> list[str]:
    """The exact paths a real run removed and wrote, each once."""
    return list(dict.fromkeys(result.removed + result.written))


def repo_relative(root: Path, folder: str) -> str:
    """``folder`` as a path relative to the repository root, or Refused.

    The changed paths of a run are relative to the root, so a folder given as
    ``./x``, ``x/`` or by its full path has to be compared in that same form.
    """
    root = root.resolve()
    given = Path(folder) if os.path.isabs(folder) else root / folder
    for form in (Path(os.path.normpath(given)), given.resolve()):
        if form == root or root in form.parents:
            return form.relative_to(root).as_posix()
    raise Refused(f"{folder}: not inside the repository")


def stage(
    root: Path,
    paths: list[str],
    *,
    no_stage_under: tuple[str, ...] = (),
    label: str = "pack",
) -> tuple[list[str], list[str], Path]:
    """Stage exactly ``paths``; returns (staged, left unstaged, the path-list file).

    A path under a folder of ``no_stage_under`` is left unstaged and returned; those
    paths are also written beside the path-list file, as ``...-unstaged-...``. No
    folder is staged as a whole, so a file the run did not write stays as it was.
    A folder outside the repository is refused before anything is staged.
    """
    root = root.resolve()
    folders = [repo_relative(root, folder) for folder in no_stage_under]
    held = [
        p
        for p in paths
        if any(f == "." or p == f or p.startswith(f + "/") for f in folders)
    ]
    staged = [p for p in paths if p not in held]
    spool = root / SPOOL_DIR
    spool.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    listing = spool / f"{label}-changed-{stamp}.paths"
    write_output(root, listing, "".join(f"{p}\n" for p in staged))
    if held:
        unstaged = spool / f"{label}-unstaged-{stamp}.paths"
        write_output(root, unstaged, "".join(f"{p}\n" for p in held))
    batches: dict[Path, list[str]] = {}
    for path in staged:
        repo, inner = in_repo(root, path)
        batches.setdefault(repo, []).append(inner)
    for repo, paths_in_repo in batches.items():
        source = listing
        if dev_checkout(root):  # each repository gets its own list, relative to it
            name = "dev" if repo != root else "main"
            source = spool / f"{label}-add-{name}-{stamp}.paths"
            write_output(root, source, "".join(f"{p}\n" for p in paths_in_repo))
        git(repo, "--literal-pathspecs", "add", f"--pathspec-from-file={source}")
    return staged, held, listing
