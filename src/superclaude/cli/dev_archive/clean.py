"""The clean-up pass over ``.dev``: which log files could go, and why the rest stay.

A candidate is a regular file under ``.dev/`` that matches a class of ``CLASSES``. It is
kept as soon as one keep rule holds, in the order of ``_early_reason`` and then the
reference search. ``plan_clean`` deletes nothing; it writes only the two files its
caller names (issue 1442, part 01).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import tarfile
import zipfile
import zlib
from collections import Counter
from collections.abc import Iterator
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

from superclaude.cli.dev_archive import core
from superclaude.cli.evidence.secrets import redact


@dataclass(frozen=True)
class FileClass:
    name: str
    pattern: str
    min_bytes: int


# A further class needs the coordinator's approval by name and a change of this table.
CLASSES = (
    FileClass(
        "jsonl-streams", "*.jsonl", 1_000_000
    ),  # raw event and transcript streams
    FileClass("run-logs", "*.log", 0),
)
DEFAULT_MIN_AGE = 7
DEFAULT_SHARED_REF = "origin/integration"
NEVER_UNDER = (".dev/tasks/", ".dev/decide/shadow/")
FROZEN_FILES = ("freeze.json", "frozen.sha256")
FROZEN_DIR = "frozen"
SUMMARY_NAME = re.compile(r"CLEANUP-SUMMARY(-[0-9]+)?\.md")
LIST_KIND = "clean"
HITS_HEAD = "candidate\tstatus\tstring\twhere\trecord\tmember\tline\n"
SUMMARY_FILE = "CLEANUP-SUMMARY.md"
SUMMARY_MAX_LINES = 1000  # a summary file stays under this many lines
SUMMARY_MAX_BYTES = 200_000  # and at or under this many bytes
SUMMARY_HEAD = (
    "# Clean-up summary\n\n"
    "Files that `superclaude dev-archive clean --write` deleted from this folder. "
    "`git show <commit>:<path>` returns a deleted file.\n\n"
    "| path | class | bytes | sha256 | lines | commit | summary |\n"
    "|---|---|---|---|---|---|---|\n"
)
# With .dev as its own repository the commit lives there, and its paths have no ".dev/".
SUMMARY_HEAD_SUBMODULE = SUMMARY_HEAD.replace(
    "`git show <commit>:<path>` returns a deleted file.",
    "`git -C .dev show <commit>:<path without .dev/>` returns a deleted file listed below.",
)
LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
_LEVEL = {word: re.compile(rf"\b{word}\b") for word in LEVELS}
_STAMP = re.compile(r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}")
NOT_LISTED = "not on the list"
CHANGED = "changed since the dry run"


@dataclass
class Hit:
    path: str  # the candidate
    string: str  # the search string that was found
    where: str  # worktree | shared-ref | archive
    record: str  # the file, or the archive, that holds the string
    member: str  # the member of the archive, else ""
    line: int
    counted: bool  # False: an ignored hit, which keeps nothing

    @property
    def place(self) -> str:
        inside = f" member {self.member}" if self.member else ""
        prefix = "on the shared ref, " if self.where == "shared-ref" else ""
        return f"{prefix}{self.record}{inside}:{self.line}"


@dataclass
class Candidate:
    cls: str
    path: str
    bytes: int
    reason: str = ""  # empty: would be deleted
    sha256: str = ""
    commit: str = ""  # the last commit that changed the file


@dataclass
class CleanPlan:
    min_age_days: int
    shared_ref: str
    not_a_record: tuple[str, ...]
    candidates: list[Candidate]
    hits: list[Hit] = field(default_factory=list)
    not_text: int = 0  # archive members that are not UTF-8 text, and so not searched

    @property
    def delete(self) -> list[Candidate]:
        return [c for c in self.candidates if not c.reason]


def class_named(name: str | None) -> tuple[FileClass, ...]:
    """The classes a run looks at, or Refused for a name that is not in the table."""
    if name is None:
        return CLASSES
    found = tuple(c for c in CLASSES if c.name == name)
    if not found:
        known = ", ".join(c.name for c in CLASSES)
        raise core.Refused(f"--class {name}: no such class (known: {known})")
    return found


def search_strings(path: str) -> list[str]:
    """The full path, then every shorter ending that still has two or more parts."""
    parts = path.split("/")
    return ["/".join(parts[k:]) for k in range(len(parts) - 1)]


def _git_bytes(root: Path, *args: str, stdin: bytes = b"", ok=(0,)) -> bytes:
    done = subprocess.run(
        ["git", "-C", str(root), *args], input=stdin, capture_output=True, check=False
    )
    if done.returncode not in ok:
        raise RuntimeError(f"git {' '.join(args)}: {done.stderr.decode().strip()}")
    return done.stdout


def _names(out: bytes) -> list[str]:
    return [n.decode("utf-8", "surrogateescape") for n in out.split(b"\0") if n]


def _candidates(root: Path, classes: tuple[FileClass, ...]) -> list[Candidate]:
    found = []
    for folder, _dirs, files in os.walk(root / ".dev"):
        for name in files:
            file = Path(folder, name)
            if file.is_symlink() or not file.is_file():
                continue
            size = file.stat().st_size
            for cls in classes:
                if fnmatchcase(name, cls.pattern) and size >= cls.min_bytes:
                    path = file.relative_to(root).as_posix()
                    found.append(Candidate(cls.name, path, size))
                    break
    return sorted(found, key=lambda c: c.path)


# ------------------------------------------------------------------ frozen studies


def _marked_studies(names: set[str]) -> set[str]:
    """The study folders that git's names mark, whether or not the marker is on disk."""
    found = set()
    for name in names:
        parts = PurePosixPath(name).parts
        if parts[-1] in FROZEN_FILES:
            found.add("/".join(parts[:-1]))
        if FROZEN_DIR in parts[:-1]:
            found.add("/".join(parts[: parts.index(FROZEN_DIR)]))
    return found


def _frozen_study(root: Path, path: str, marked: set[str]) -> str | None:
    """The folder that makes ``path`` part of a frozen study, or None."""
    folder = (root / path).parent
    while folder != root:
        if (
            folder.relative_to(root).as_posix() in marked
            or any((folder / name).is_file() for name in FROZEN_FILES)
            or (folder / FROZEN_DIR).is_dir()
        ):
            return folder.relative_to(root).as_posix()
        folder = folder.parent
    return None


def _is_frozen_record(name: str) -> bool:
    parts = PurePosixPath(name).parts
    return bool(parts) and (parts[-1] in FROZEN_FILES or FROZEN_DIR in parts[:-1])


def _archives(root: Path) -> list[Path]:
    folder = core.archive_dir(root)
    if not folder.is_dir():
        return []
    return sorted(
        p for p in folder.iterdir() if p.is_file() and p.name.endswith((".zip", ".tgz"))
    )


def _members(path: Path, frozen_only: bool = False) -> Iterator[tuple[str, bytes]]:
    """(member name, bytes) of the regular files of an archive, read in memory."""
    try:
        if path.name.endswith(".zip"):
            with zipfile.ZipFile(path) as archive:
                for info in archive.infolist():
                    if not info.is_dir() and (
                        not frozen_only or _is_frozen_record(info.filename)
                    ):
                        yield info.filename, archive.read(info)
            return
        with tarfile.open(path, "r:gz") as tar:
            for member in tar:
                if member.isfile() and (
                    not frozen_only or _is_frozen_record(member.name)
                ):
                    handle = tar.extractfile(member)
                    if handle is not None:
                        yield member.name, handle.read()
    except (zipfile.BadZipFile, tarfile.TarError, OSError, EOFError, zlib.error) as e:
        # an archive that cannot be read cannot be searched: stop, never read it as empty
        raise core.Refused(f"{path.name}: the archive cannot be read: {e}") from e


def _frozen_records(
    root: Path, tracked: set[str], head: dict[str, str]
) -> list[tuple[str, bytes]]:
    """(place, bytes) of every frozen record: tracked files and members of archives."""
    records = []
    for name in sorted(tracked | set(head)):
        file = root / name
        if not _is_frozen_record(name):
            continue
        if file.is_file() and not file.is_symlink():
            records.append((name, file.read_bytes()))
        else:  # deleted or replaced without a commit: the copy git still holds
            rev = "" if name in tracked else "HEAD"
            repo, inner = core.in_repo(root, name)
            records.append((name, _git_bytes(repo, "show", f"{rev}:{inner}")))
    for archive in _archives(root):
        for member, data in _members(archive, frozen_only=True):
            records.append((f"{archive.name} member {member}", data))
    return records


# ------------------------------------------------------------------ the rules before the search


def _keep_where(keep: list[tuple[str, str]], path: str) -> str | None:
    """file:line of the keep list that names ``path`` or a folder that holds it."""
    for text, where in keep:
        if path == text or path.startswith(text + "/"):
            return where
    for pattern, where in core.EXTRA_KEEP:
        if core._parts_match(pattern, path):
            return where
    return None


@dataclass
class _State:
    root: Path
    tracked: set[str]
    head: dict[str, str]  # path -> blob of HEAD
    keep: list[tuple[str, str]]
    frozen: list[tuple[str, bytes]]
    marked: set[str]  # study folders by git's names
    cutoff: date
    min_age_days: int
    shared_ref: str
    item_ref: str  # the shared branch of the repository that holds the candidates


def _dev_shared_ref(root: Path) -> str:
    """The default branch of the ``.dev`` repository, as its remote names it."""
    ref = core.git(
        root / ".dev", "symbolic-ref", "--quiet", "refs/remotes/origin/HEAD", ok=(0, 1)
    ).strip()
    if not ref:
        raise core.Refused(
            ".dev has no origin/HEAD; run `git -C .dev remote set-head origin --auto`"
        )
    return ref.removeprefix("refs/remotes/")


def _early_reason(state: _State, item: Candidate) -> str:
    """The first keep rule before the reference search that holds for ``item``, or ''."""
    root, path = state.root, item.path
    if any(c in path for c in "\t\n\r"):
        return "its name holds a tab or a line break"  # it would break a row
    if path not in state.tracked:
        return "git does not track the file (untracked or ignored)"
    for prefix in NEVER_UNDER:
        if path.startswith(prefix):
            return f"under {prefix}"
    study = _frozen_study(root, path, state.marked)
    if study:
        return f"inside a frozen study ({study})"
    strings = [
        s.encode("utf-8", "surrogateescape")
        for s in (*search_strings(path), path.rsplit("/", 1)[-1])
    ]
    for place, data in state.frozen:
        if place != path and any(s in data for s in strings):
            return f"a frozen record names it ({place})"
    where = _keep_where(state.keep, path)
    if where:
        return f"on the keep list ({where})"
    # --no-filters: the bytes on disk must be the stored ones, or git cannot give them back
    repo, inner = core.in_repo(root, path)
    blob = core.git(repo, "hash-object", "--no-filters", "--", inner).strip()
    if state.head.get(path) != blob:
        return "its content differs from the blob HEAD holds"
    added = core.age_date(root, path)
    if added is None:
        return "no commit added a file at this path"
    if datetime.fromisoformat(added.replace("Z", "+00:00")).date() > state.cutoff:
        return f"younger than {state.min_age_days} days"
    item.commit = core.git(
        repo, "log", "-1", "--format=%H", "--", core._lit(inner)
    ).strip()
    ancestor = subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "merge-base",
            "--is-ancestor",
            item.commit,
            state.item_ref,
        ],
        capture_output=True,
        check=False,
    ).returncode
    if ancestor != 0:
        return f"its last change ({item.commit[:12]}) is not on {state.item_ref}"
    if core.secret_hit(root / path):
        return "has a secret hit"
    return ""


# ------------------------------------------------------------------ the reference search


def _grep(root: Path, patterns: list[str], *where: str) -> list[tuple[str, int, str]]:
    """(record, line number, line) of every line of a tracked text file that holds a pattern.

    ``where`` is empty for the working tree, or a tree-ish and/or ``--`` with pathspecs.
    """
    if not patterns:
        return []
    out = _git_bytes(
        root,
        "grep",
        "--no-color",
        "--no-column",
        "--full-name",
        "-F",
        "-I",
        "-n",
        "-z",
        "-f",
        "-",
        *where,
        stdin="".join(f"{p}\n" for p in patterns).encode("utf-8", "surrogateescape"),
        ok=(0, 1),  # 1 is "no match"; anything above is a failed search
    )
    lines = []
    for row in out.split(b"\n"):
        cells = row.split(b"\0", 2)
        if len(cells) == 3:
            name, number, text = (c.decode("utf-8", "surrogateescape") for c in cells)
            lines.append((name, int(number), text))
    return lines


class _Search:
    def __init__(self, plan: CleanPlan, items: list[Candidate]):
        self.plan = plan
        self.by_short: dict[str, list[Candidate]] = {}
        for item in items:
            self.by_short.setdefault(search_strings(item.path)[-1], []).append(item)
        self.seen: set[tuple[str, str, str, int]] = set()

    def _counted(self, record: str, member: str) -> bool:
        name = member or record
        if SUMMARY_NAME.fullmatch(name.rsplit("/", 1)[-1]):
            return False
        return not any(
            f == "." or p == f or p.startswith(f + "/")
            for f in self.plan.not_a_record
            for p in (record, member)
            if p
        )

    def add(
        self,
        item: Candidate,
        string: str,
        where: str,
        record: str,
        member: str,
        line: int,
    ) -> None:
        if where != "archive" and record == item.path:
            return  # the candidate itself is not a record of the candidate
        key = (item.path, record, member, line)
        if key in self.seen:
            return  # the same line of the same record, already found
        self.seen.add(key)
        self.plan.hits.append(
            Hit(
                item.path,
                string,
                where,
                record,
                member,
                line,
                self._counted(record, member),
            )
        )

    def line(
        self, text: str, where: str, record: str, member: str, number: int
    ) -> None:
        """Record a hit for every candidate one of whose path endings is in ``text``."""
        for short, items in self.by_short.items():
            if short in text:
                for item in items:
                    longest = next(s for s in search_strings(item.path) if s in text)
                    self.add(item, longest, where, record, member, number)


def _entry_folder(path: str) -> str:
    """``.dev/<area>/<entry>`` of a candidate, or its own folder when it lies higher."""
    parts = path.split("/")
    return "/".join(parts[:3]) if len(parts) > 3 else "/".join(parts[:-1])


def _reference_search(root: Path, plan: CleanPlan, items: list[Candidate]) -> None:
    search = _Search(plan, items)
    shorts = sorted(search.by_short)
    # git grep does not look inside a submodule, so each repository is searched
    repos = [(root, "", plan.shared_ref)]
    if core.dev_checkout(root):
        repos.append((root / ".dev", ".dev/", _dev_shared_ref(root)))
    for repo, lead, ref in repos:
        for record, number, text in _grep(repo, shorts):
            search.line(text, "worktree", lead + record, "", number)
        prefix = ref + ":"
        for record, number, text in _grep(repo, shorts, ref):
            record = lead + record.removeprefix(prefix)
            search.line(text, "shared-ref", record, "", number)
    for item in items:  # the bare file name, in the candidate's own entry folder only
        name = item.path.rsplit("/", 1)[-1]
        repo, inner = core.in_repo(root, _entry_folder(item.path))
        lead = ".dev/" if repo != root else ""
        for record, number, _text in _grep(repo, [name], "--", core._lit(inner)):
            search.add(item, name, "worktree", lead + record, "", number)
    needles = [(s.encode("utf-8", "surrogateescape"), s) for s in shorts]
    for archive in _archives(root) if items else []:
        for member, data in _members(archive):
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                plan.not_text += 1
                continue
            if not any(raw in data for raw, _ in needles):
                continue
            for number, row in enumerate(data.decode("utf-8").split("\n"), 1):
                record = f"{core.ARCHIVE_DIR}/{archive.name}"
                search.line(row, "archive", record, member, number)


# ------------------------------------------------------------------ the dry run


def plan_clean(
    root: Path,
    *,
    class_name: str | None = None,
    min_age_days: int = DEFAULT_MIN_AGE,
    shared_ref: str = DEFAULT_SHARED_REF,
    not_a_record: tuple[str, ...] = (),
    today: date | None = None,
    list_out: Path | None = None,
    hits_out: Path | None = None,
) -> CleanPlan:
    """Every candidate with what a clean-up would do; deletes nothing.

    Only ``list_out`` and ``hits_out``, when given, are written.
    """
    root = root.resolve()
    classes = class_named(class_name)
    verify = subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "rev-parse",
            "--verify",
            "--quiet",
            f"{shared_ref}^{{commit}}",
        ],
        capture_output=True,
        check=False,
    )
    if verify.returncode != 0:
        raise core.Refused(f"--shared-ref {shared_ref}: no such commit")
    ignored = tuple(sorted(core.repo_relative(root, p) for p in not_a_record))
    plan = CleanPlan(min_age_days, shared_ref, ignored, _candidates(root, classes))
    repo, inner = core.in_repo(root, ".dev")
    lead = ".dev/" if repo != root else ""
    tracked = {
        lead + n for n in _names(_git_bytes(repo, "ls-files", "-z", "--", inner))
    }
    head = {}
    for entry in _names(_git_bytes(repo, "ls-tree", "-r", "-z", "HEAD", "--", inner)):
        meta, name = entry.split("\t", 1)
        head[lead + name] = meta.split()[2]
    state = _State(
        root,
        tracked,
        head,
        # N11: a string that names only .dev or a first-level folder keeps nothing here
        [
            (t, w)
            for t, w in core.collected_strings(root)
            if t.count("/") >= 2 or (root / t).is_file()
        ],
        _frozen_records(root, tracked, head) if plan.candidates else [],
        _marked_studies(tracked | set(head)),
        (today or datetime.now(timezone.utc).date()) - timedelta(days=min_age_days),
        min_age_days,
        shared_ref,
        _dev_shared_ref(root) if repo != root else shared_ref,
    )
    left = []
    for item in plan.candidates:
        item.reason = _early_reason(state, item)
        if not item.reason:
            left.append(item)
    _reference_search(root, plan, left)
    first: dict[str, Hit] = {}
    for hit in plan.hits:
        if hit.counted:
            first.setdefault(hit.path, hit)
    for item in left:
        if item.path in first:
            item.reason = f"a record names it ({first[item.path].place})"
        else:
            item.sha256 = core.sha256_file(root / item.path)
    if list_out is not None:
        write_list(root, plan, list_out)
    if hits_out is not None:
        write_hits(root, plan, hits_out)
    return plan


def write_list(root: Path, plan: CleanPlan, target: Path) -> None:
    """The exact list of a dry run: a first line, then one row per file to delete."""
    head = core.git(core.in_repo(root, ".dev")[0], "rev-parse", "HEAD").strip()
    first = (
        LIST_KIND,
        plan.min_age_days,
        plan.shared_ref,
        json.dumps(list(plan.not_a_record)),
        head,
    )
    lines = ["\t".join(str(c) for c in first) + "\n"]
    for item in plan.delete:
        cells = (item.cls, item.path, item.bytes, item.sha256, item.commit)
        lines.append("\t".join(str(c) for c in cells) + "\n")
    target.parent.mkdir(parents=True, exist_ok=True)
    core.write_output(root, target, "".join(lines))


def write_hits(root: Path, plan: CleanPlan, target: Path) -> None:
    """Every hit of the reference search, counted and ignored, one row each, no cap."""
    lines = [HITS_HEAD]
    for hit in plan.hits:
        cells = (
            hit.path,
            "counted" if hit.counted else "ignored",
            hit.string,
            hit.where,
            hit.record,
            hit.member or "-",
            hit.line,
        )
        lines.append("\t".join(str(c).replace("\t", " ") for c in cells) + "\n")
    target.parent.mkdir(parents=True, exist_ok=True)
    core.write_output(root, target, "".join(lines), errors="surrogateescape")


# ------------------------------------------------------------------ the real run


@dataclass
class CleanResult:
    plan: CleanPlan
    deleted: list[Candidate] = field(default_factory=list)
    left: list[tuple[str, str]] = field(default_factory=list)  # (path, why)
    summaries: list[str] = field(default_factory=list)  # the summary files written
    errors: list[str] = field(default_factory=list)

    @property
    def changed(self) -> list[str]:
        """The exact paths the run removed and wrote, each once."""
        return [c.path for c in self.deleted] + self.summaries


def summarize(name: str, data: bytes) -> str:
    """A mechanical summary of a file's content, with every token replaced."""
    # redacted before anything is cut or picked: a cut token would no longer be found
    text = redact(data.decode("utf-8", "replace"))
    if name.endswith(".jsonl"):
        counts: Counter[str] = Counter()
        for row in text.splitlines():
            try:
                record = json.loads(row)
            except ValueError:
                continue
            if isinstance(record, dict):
                key = next((k for k in ("type", "event", "kind") if k in record), None)
                if key:
                    # a JSON escape can give a lone surrogate, which cannot be written
                    value = str(record[key])[:80].encode("utf-8", "replace").decode()
                    counts[f"{key}={value}"] += 1
        stamps = _STAMP.findall(text)
        per = ", ".join(f"{v}: {n}" for v, n in counts.most_common(10))
        when = f"first timestamp {stamps[0]}, last {stamps[-1]}" if stamps else ""
        out = f"records per value: {per or 'no type, event or kind key'}; {when or 'no timestamp'}"
    else:
        lines = text.splitlines()
        levels = ", ".join(
            f"{word} {sum(1 for line in lines if found.search(line))}"
            for word, found in _LEVEL.items()
        )
        tail = [line.strip()[:200] for line in lines if line.strip()][-5:]
        out = f"lines per level: {levels}; last lines: {' / '.join(tail)}"
    return redact(out)


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def _summary_file(folder: Path, number: int) -> Path:
    return folder / (SUMMARY_FILE if number == 1 else f"CLEANUP-SUMMARY-{number}.md")


def append_summary(
    root: Path, item: Candidate, data: bytes, written: list[str] | None = None
) -> Path:
    """Append the row of a file that is about to be deleted; returns the summary file.

    The row goes to ``CLEANUP-SUMMARY.md`` in the file's own folder, or to the first
    ``CLEANUP-SUMMARY-<n>.md`` that stays under the line and byte limits with it.
    The file is only ever appended to, so a write that fails loses no earlier row.
    ``written`` receives the name of the summary file as soon as it is open for writing.
    """
    count = data.count(b"\n") + (1 if data and not data.endswith(b"\n") else 0)
    cells = (
        f"`{item.path}`",
        item.cls,
        len(data),
        item.sha256,
        count,
        item.commit,
        summarize(item.path, data),
    )
    row = ("| " + " | ".join(_cell(str(c)) for c in cells) + " |\n").encode(
        "utf-8", "surrogateescape"
    )
    folder = (root / item.path).parent
    head = SUMMARY_HEAD_SUBMODULE if core.dev_checkout(root) else SUMMARY_HEAD
    number = 1
    while True:
        target = _summary_file(folder, number)
        if target.is_symlink():
            raise OSError(f"{target}: the summary file is a symbolic link")
        old = target.read_bytes() if target.exists() else b""
        more = row
        if not old:
            more = head.encode() + row
        elif head == SUMMARY_HEAD_SUBMODULE and head.encode() not in old:
            # rows above came from before .dev was its own repository; theirs stays true
            more = b"\n" + head.encode() + row
        elif not old.endswith(b"\n"):
            more = b"\n" + row
        new = old + more
        fits = new.count(b"\n") < SUMMARY_MAX_LINES and len(new) <= SUMMARY_MAX_BYTES
        if fits or not old:  # a new file always takes its first row
            with target.open("ab") as handle:
                name = target.relative_to(root).as_posix()
                if written is not None and name not in written:
                    written.append(name)
                handle.write(more)
            return target
        number += 1


def _row_written(summary: Path, item: Candidate) -> bool:
    """True when the reopened summary file holds the row of ``item`` with its sha256."""
    start = f"| {_cell(f'`{item.path}`')} | ".encode("utf-8", "surrogateescape")
    for line in summary.read_bytes().split(b"\n"):
        if line.startswith(start):
            cells = line.split(b" | ")
            if len(cells) > 3 and cells[3].decode("ascii", "replace") == item.sha256:
                return True
    return False


def run_clean(
    root: Path,
    *,
    class_name: str | None,
    list_file: Path | None,
    list_sha256: str | None,
    min_age_days: int = DEFAULT_MIN_AGE,
    shared_ref: str = DEFAULT_SHARED_REF,
    not_a_record: tuple[str, ...] = (),
    today: date | None = None,
) -> CleanResult:
    """Delete the files of one class that the list names and no keep rule keeps now.

    Every keep rule is evaluated again. A file is removed only after its row was
    appended to the summary file of its folder and read back with the same sha256.
    """
    root = root.resolve()
    if class_name is None:
        raise core.Refused("a real run needs one named --class")
    class_named(class_name)
    head, rows = core.read_list(list_file, list_sha256, LIST_KIND, 5, head_cells=5)
    ignored = sorted(core.repo_relative(root, p) for p in not_a_record)
    now = (str(min_age_days), shared_ref, json.dumps(ignored))
    labels = ("minimum age", "shared ref", "--not-a-record paths")
    for label, was, given in zip(labels, head[1:4], now):
        if was != given:
            raise core.Refused(
                f"{list_file}: the list was made with {label} {was}, this run has {given}"
            )
    plan = plan_clean(
        root,
        class_name=class_name,
        min_age_days=min_age_days,
        shared_ref=shared_ref,
        not_a_record=not_a_record,
        today=today,
    )
    listed = {row[1]: row[3] for row in rows if row[0] == class_name}
    result = CleanResult(plan)
    for item in plan.candidates:
        if item.path not in listed:
            result.left.append((item.path, item.reason or NOT_LISTED))
            continue
        file = root / item.path
        data = file.read_bytes()
        item.sha256 = hashlib.sha256(data).hexdigest()
        if item.sha256 != listed[item.path]:
            result.left.append((item.path, CHANGED))
            continue
        if item.reason:
            result.left.append((item.path, item.reason))
            continue
        try:
            summary = append_summary(root, item, data, result.summaries)
            if not _row_written(summary, item):
                raise OSError(f"{summary}: the row was not found when read back")
            file.unlink()
        except OSError as error:
            result.errors.append(f"{item.path}: not deleted: {error}")
            continue
        result.deleted.append(item)
    found = {item.path for item in plan.candidates}
    for path in listed:
        if path not in found:
            result.left.append((path, "on the list, but no such file of the class now"))
    return result
