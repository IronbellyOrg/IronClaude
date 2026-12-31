"""``superclaude evidence``: capture output as a summary, and check what may be committed.

The rules live in ``vcs_evidence.py`` of the sc-git-protocol skill, which is loaded by
file path; the spool, redaction and summaries are the sibling modules of this one.
"""

from __future__ import annotations

import importlib.util
import os
import re
import signal
import stat
import subprocess
import sys
import tempfile
import uuid
from contextlib import contextmanager
from fnmatch import fnmatch
from pathlib import Path
from typing import NamedTuple

import click

from superclaude.cli.evidence import checked_repo
from superclaude.cli.evidence.secrets import redact
from superclaude.cli.evidence.spool import Capture, Identity
from superclaude.cli.evidence.summarize import KINDS, summarize

_POLICY = "skills/sc-git-protocol/scripts/vcs_evidence.py"
# Windows has no SIGHUP, and this module is imported with the whole command line.
_SIGNALS = tuple(
    getattr(signal, name)
    for name in ("SIGINT", "SIGTERM", "SIGHUP")
    if hasattr(signal, name)
)


class _Failure(Exception):
    """A reason to stop, and the exit code to stop with."""

    def __init__(self, why: str, code: int = 1):
        super().__init__(why)
        self.code = code


class _Interrupted(BaseException):
    """A signal; no ``except Exception`` may swallow it."""


def _say(text: str, err: bool = True) -> None:
    """Print one line: no secret, and no line end or odd byte from a path."""
    line = "".join(
        c if c.isprintable() else c.encode("unicode_escape").decode()
        for c in redact(text)
    )
    click.echo(line, err=err)


def _git(root: Path | None, *args: str) -> bytes:
    command = ["git", "--no-replace-objects", "--literal-pathspecs"]
    if root:
        command += ["-C", str(root)]
    done = subprocess.run([*command, *args], capture_output=True)
    if done.returncode:
        why = done.stderr.decode("utf-8", "replace").strip().split("\n")[0]
        raise _Failure(f"git {args[0]} failed: {why}")
    return done.stdout


def _top() -> Path:
    return Path(os.fsdecode(_git(None, "rev-parse", "--show-toplevel")[:-1]))


# ``capture`` and ``check --files`` are run by the retry steps of /sc:implement: they
# use a checked repository (checked_repo.py).
def _checked_top() -> Path:
    found = checked_repo.top()
    if found is None:
        raise _Failure("git rev-parse failed: not inside a checked repository")
    return found


def _checked_git(root: Path, *args: str) -> None:
    command = checked_repo.command(root)
    if command is None:
        raise _Failure(f"git {args[0]} failed: no checked repository at {root}")
    command += ["--no-replace-objects", "--literal-pathspecs"]
    env = checked_repo.environment()
    if subprocess.run([*command, *args], capture_output=True, env=env).returncode:
        raise _Failure(f"git {args[0]} failed")


def _load_policy(top: Path, checked: bool = False):
    """The installed copy, else the project's synced copy, else the checkout source.

    ``checked`` (``capture`` and ``check --files``): the installed copy, else the one
    packaged with this program, never a file of the checkout.
    """
    installed = Path.home() / ".claude" / _POLICY
    places = (
        (installed, Path(__file__).resolve().parents[2] / _POLICY)
        if checked
        else (
            installed,
            top / ".claude" / _POLICY,
            top / "src/superclaude" / _POLICY,  # in-checkout fallback, listed last
        )
    )
    for path in places:
        if path.is_file():
            spec = importlib.util.spec_from_file_location("vcs_evidence", path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module
    raise _Failure(
        "E-EVIDENCE-POLICY-MISSING: no vcs_evidence.py in the installed, project or "
        "checkout copy of the sc-git-protocol skill"
    )


@click.group("evidence")
def evidence_group() -> None:
    """Keep bulky output out of commits: capture it, and check what is staged."""


# --- capture --------------------------------------------------------------------


@contextmanager
def _interruptible():
    """Turn a stop signal into an exception, so that the cleanup still runs."""

    def stop(number, _frame):
        for each in _SIGNALS:  # a second signal must not cut the cleanup short
            signal.signal(each, signal.SIG_IGN)
        raise _Interrupted(number)

    old = {
        each: signal.signal(each, stop)
        for each in _SIGNALS
        if signal.getsignal(each) != signal.SIG_IGN
    }
    try:
        yield
    finally:
        for each, handler in old.items():
            signal.signal(each, handler)


@contextmanager
def _held():
    """Deliver a stop signal only after this block, which moves files."""
    old = signal.pthread_sigmask(signal.SIG_BLOCK, _SIGNALS)
    try:
        yield
    finally:
        signal.pthread_sigmask(signal.SIG_SETMASK, old)


def _run(argv: tuple[str, ...], spool: Capture) -> int:
    """Run ``argv`` with both streams going to the spool; a write error is raised."""
    with spool.open_staging() as sink:
        try:
            child = subprocess.Popen(
                argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT
            )
        except (OSError, ValueError) as error:
            code = 126 if isinstance(error, PermissionError) else 127
            raise _Failure(f"cannot start {argv[0]}: {error}", code) from error
        try:
            for block in iter(lambda: child.stdout.read1(1 << 16), b""):
                sink.write(block)
            return child.wait()
        finally:
            if child.poll() is None:
                child.kill()
                child.wait()
            child.stdout.close()


# Files whose ``file:line`` citations (the ledger's ``evidence=`` and ``notes@`` tokens
# among them) keep a file from being moved.
_CITING = ("progress.md", "*brief*.md", "*review*.md", "*advice*.md", "*notes*.md")
_STATES = ("to-do", "done", "archive")


def _citation(text: str, source: Path, root: Path) -> int | None:
    """The line of ``text`` that cites ``source``, or None.

    A citation may spell any tail of the path: the name alone, a package-relative
    path or a repo-relative one. A package is the same in any of its state folders.
    """
    inside = source.is_relative_to(root)
    parts = source.relative_to(root).parts if inside else source.parts[1:]
    for found in re.finditer(re.escape(source.name) + r":\d", text):
        at = found.start()
        if text.endswith(f"{source.parent}/", 0, at):  # the absolute spelling
            return text.count("\n", 0, at) + 1
        for part in reversed(parts[:-1]):
            for name in _STATES if part in _STATES else (part,):
                if text.endswith(f"{name}/", 0, at):
                    at -= len(name) + 1
                    break
            else:
                break
        before = text[:at]
        if before.endswith("/"):  # more path: only ``./``, ``../`` or the root
            cited = before.endswith(f"{root}/") or re.search(
                r"(?<![\w./-])(?:\.{1,2}/)+\Z", before
            )
        else:
            cited = not before or before[-1] in " \t\r\n`'\"([<>{@=,:*|"
        if cited:
            return before.count("\n") + 1
    return None


def _refuse_cited(root: Path, owner: str, source: Path) -> None:
    """Refuse to move a file that a record of the same owner points at."""
    dev = root / ".dev"
    folders = [*dev.glob(f"*/{owner}"), *dev.glob(f"tasks/*/{owner}")]
    if owner.startswith("issue-"):
        folders.append(dev / "issues" / owner[len("issue-") :])
    inside = source.is_relative_to(root)
    parts = source.relative_to(root).parts if inside else source.parts[1:]
    if inside and parts[:2] == (".dev", "tasks") and len(parts) > 4:
        folders.append(root.joinpath(*parts[:4]))  # the package that holds the file
    for folder in dict.fromkeys(folders):
        for path in sorted(folder.rglob("*.md")):
            if path == source:
                continue
            text = path.read_bytes().decode("utf-8", "surrogateescape")
            record = any(fnmatch(path.name.lower(), p) for p in _CITING)
            # A ledger chosen with ``--ledger`` has any name, but always this header.
            if not record and not text.startswith("# implement ledger"):
                continue
            if line := _citation(text, source, root):
                where = f"{path.relative_to(root)}:{line}"
                raise _Failure(f"cited-evidence: {source} is cited at {where}")


def _first_lines(out: Path, count: int) -> list[bytes]:
    """The first ``count`` lines of ``out``, which the new summary keeps on top."""
    if not count:
        return []
    lines = out.read_bytes().split(b"\n") if out.exists() else [b""]
    if lines[-1] == b"":
        del lines[-1]
    if len(lines) < count:
        raise _Failure(f"--keep-first {count}: {out} has {len(lines)} lines")
    if any(line.startswith((b"raw: ", b"@@ raw ")) for line in lines[:count]):
        raise _Failure(f"--keep-first {count}: would keep lines of an old summary")
    return lines[:count]


def _swap(out: Path, data: bytes) -> None:
    """Put ``data`` at ``out`` in one step: the old file or the whole new one."""
    temp = out.parent / f".evidence-{uuid.uuid4().hex}.tmp"
    try:
        with os.fdopen(os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL), "wb") as f:
            os.fchmod(f.fileno(), 0o644)
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        os.replace(temp, out)
    finally:
        temp.unlink(missing_ok=True)


def _capture(kind, out, owner, keep_first, source, task_start, attempt, argv) -> int:
    root = _checked_top()
    _load_policy(root, checked=True)  # no copy of the rules, no capture
    out = Path(os.path.abspath(out))
    if out.is_dir():
        raise _Failure(f"--out is a folder: {out}")
    generated = not attempt
    attempt = attempt or uuid.uuid4().hex
    identity = Identity(owner, task_start, attempt, kind, os.path.relpath(out, root))
    stem = re.sub(r"[^A-Za-z0-9._-]", "-", out.stem).lstrip("._-")[:64] or "capture"
    with Capture(root, identity, stem=stem, out=out, throwaway=generated) as spool:
        out.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryFile(dir=out.parent):  # fail before the command runs
            pass
        first = _first_lines(out, keep_first)
        if orphan := spool.orphan:
            summary = summarize(
                kind,
                root / orphan.path,
                argv=orphan.argv,
                exit_code=None,
                complete=False,
                first_lines=first,
            )
            _swap(out, summary.render(orphan))
            raise _Failure(
                "an earlier run of this identity left no summary; wrote it as "
                "interrupted and ran nothing"
            )
        exit_code = None
        if source is None:
            exit_code = _run(argv, spool)
        else:
            source = Path(os.path.abspath(source))  # a symlink in it is refused
            _refuse_cited(root, owner, source)
            with _held():
                spool.import_file(source)
        staged = spool.sanitize()
        summary = summarize(
            kind, staged, argv=argv, exit_code=exit_code, first_lines=first
        )
        with _held():
            record = spool.publish(
                argv=argv,
                exit_code=exit_code,
                result=summary.result,
                complete=summary.complete,
            )
            if not record.reused:
                try:
                    _swap(out, summary.render(record))
                except OSError as error:
                    raise _Failure(
                        f"{error}; the sanitized raw copy is at {record.path}"
                    ) from error
                spool.forget(record)
    return exit_code or 0


@evidence_group.command("capture")
@click.option("--kind", required=True, help=f"One of: {', '.join(KINDS)}.")
@click.option("--out", required=True, help="The summary file to write.")
@click.option("--owner", required=True, help="Name of the spool folder.")
@click.option("--keep-first", type=click.IntRange(0), default=0, metavar="N")
@click.option("--from", "source", help="Move this file in instead of running ARGV.")
@click.option("--task-start", default="", help="Part of the capture identity.")
@click.option(
    "--attempt",
    help="Part of the capture identity; without it every run is a new one.",
)
@click.argument("argv", nargs=-1, type=click.UNPROCESSED)
def capture_command(
    kind, out, owner, keep_first, source, task_start, attempt, argv
) -> None:
    """Run ARGV (after ``--``), keep its output in the spool and write a summary.

    Exits with the exit code of ARGV, or non-zero when the capture itself fails.
    """
    if kind not in KINDS or bool(argv) == (source is not None):
        why = (
            f"unknown kind {kind}"
            if kind not in KINDS
            else "give either --from or a command after --"
        )
        _say(f"E-EVIDENCE-CAPTURE {why}")
        sys.exit(2)
    try:
        with _interruptible():
            code = _capture(
                kind,
                out,
                owner,
                keep_first,
                source,
                task_start,
                attempt,
                argv,
            )
    except _Interrupted as stop:
        _say(f"E-EVIDENCE-CAPTURE stopped by signal {stop.args[0]}")
        sys.exit(128 + stop.args[0])
    except Exception as error:  # every failure ends non-zero, with one line
        _say(f"E-EVIDENCE-CAPTURE {error}")
        sys.exit(getattr(error, "code", 1) if isinstance(error, _Failure) else 1)
    sys.exit(128 - code if code < 0 else code)


# --- check ----------------------------------------------------------------------


class _Entry(NamedTuple):
    path: str
    mode: str  # the new mode; "000000" for a deleted path
    old: tuple[str, ...]  # the blob in each parent
    sha: str
    status: str


def _entries(output: bytes):
    """``(commit, entries)`` of ``--raw -z`` output; the commit is None for the index."""
    commit, entries = None, []
    tokens = iter(output.split(b"\0"))
    for token in tokens:
        token = token.lstrip(b"\n")
        if token.startswith(b":"):
            parents = len(token) - len(token.lstrip(b":"))
            fields = token[parents:].decode().split(" ")
            modes, shas = fields[: parents + 1], fields[parents + 1 : 2 * parents + 2]
            path = next(tokens).decode("utf-8", "surrogateescape")
            entries.append(
                _Entry(path, modes[-1], tuple(shas[:-1]), shas[-1], fields[-1])
            )
        elif token:
            if entries:
                yield commit, entries
            commit, entries = token.decode(), []
    if entries:
        yield commit, entries


def _moved(
    root: Path, commit: str | None, entry: _Entry, gone: dict, lead: tuple[str, ...]
) -> bool:
    """The same blob, moved because the whole package went to another state folder.

    ``lead`` is where the tasks folder sits: ``(".dev",)``, or nothing with --dev-root.
    """
    parts = entry.path.split("/")
    n = len(lead)
    if (
        parts[: n + 1] != [*lead, "tasks"]
        or len(parts) < n + 4
        or parts[n + 1] not in _STATES
    ):
        return False
    if set(entry.status) != {"A"}:
        return False
    for state in _STATES:
        folder = "/".join([*lead, "tasks", state, parts[n + 2]])
        if entry.sha not in gone.get("/".join([folder, *parts[n + 3 :]]), ()):
            continue
        listing = ("ls-tree", "-r", "-z", "--name-only", commit)
        if not commit:
            listing = ("ls-files", "-z")
        if _git(root, *listing, "--", folder):
            continue
        # whole: every old file arrives here, none is dropped on the way
        here = "/".join(parts[: n + 3])
        kept = set(_git(root, *listing, "--", here).split(b"\0"))
        if all(
            (here + path[len(folder) :]).encode("utf-8", "surrogateescape") in kept
            for path in gone
            if path.startswith(f"{folder}/")
        ):
            return True
    return False


class _Blobs:
    """One ``cat-file --batch`` process, read one blob at a time."""

    def __init__(self, root: Path):
        self.process = subprocess.Popen(
            ["git", "--no-replace-objects", "-C", str(root), "cat-file", "--batch"],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
        )

    def read(self, sha: str) -> bytes:
        self.process.stdin.write(sha.encode() + b"\n")
        self.process.stdin.flush()
        head = self.process.stdout.readline().split()
        if len(head) != 3 or head[1] != b"blob":
            raise _Failure(f"cannot read blob {sha}")
        data = self.process.stdout.read(int(head[2]) + 1)
        if len(data) != int(head[2]) + 1:
            raise _Failure(f"cannot read blob {sha}")
        return data[:-1]

    def close(self) -> None:
        self.process.stdin.close()
        self.process.stdout.close()
        self.process.wait()


def _refusal(
    policy, path: str, data: bytes, moved: bool = False, prefix: str = ""
) -> str | None:
    """``prefix`` is put in front of ``path`` for the rules only, never in the message."""
    fact = policy.Fact(
        prefix + path,
        data.decode("utf-8", "replace"),
        len(data),
        moved_unchanged=moved,
    )
    verdict = policy.decide(fact)
    if isinstance(verdict, policy.Refuse):
        return policy.refusal_line(path, verdict)
    return None


def _check_changes(policy, root: Path, output: bytes, prefix: str = "") -> list[str]:
    """The refusals among the files each commit (or the index) adds or changes."""
    refused, seen = [], set()
    blobs = _Blobs(root)
    try:
        for commit, entries in _entries(output):
            gone = {e.path: e.old for e in entries if e.mode == "000000"}
            for entry in entries:
                if "U" in entry.status:
                    raise _Failure(f"unmerged path: {entry.path}")
                if entry.mode in ("000000", "160000"):  # deleted, or a submodule
                    continue
                if not (prefix + entry.path).startswith(".dev/"):
                    continue
                lead = () if prefix else (".dev",)
                moved = _moved(root, commit, entry, gone, lead)
                if (entry.path, entry.sha, moved) in seen:
                    continue
                seen.add((entry.path, entry.sha, moved))
                data = blobs.read(entry.sha)
                line = _refusal(policy, entry.path, data, moved, prefix)
                if line:
                    refused.append(line)
    finally:
        blobs.close()
    return list(dict.fromkeys(refused))


_RAW = ("--raw", "-z", "--no-renames", "--no-abbrev", "--ignore-submodules=none")


def _range_output(root: Path, spec: str, exclude: tuple[str, ...]) -> bytes:
    """The changes of every commit of ``<a>...<b>`` not in ``<a>`` or in ``exclude``."""
    ends = spec.split("...")
    if len(ends) != 2 or not all(ends):
        raise _Failure(f"--range wants <a>...<b>, not {spec}")
    if _git(root, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise _Failure("shallow clone: fetch the full history first")
    base, head, *others = (
        _git(root, "rev-parse", "--verify", "--end-of-options", f"{end}^{{commit}}")
        .decode()
        .strip()
        for end in (*ends, *exclude)
    )
    # A merge lists only what differs from every parent: what the merge itself added.
    return _git(
        root,
        "log",
        "--format=%x00%H",
        "--root",
        "--diff-merges=combined",
        "--no-show-signature",
        *_RAW,
        head,
        *(f"^{commit}" for commit in (base, *others)),
        "--",
    )


def _check_files(
    policy, root: Path, paths, prefix: str = ""
) -> tuple[list[str], list[str]]:
    """``(refusals, problems)`` for the work-tree bytes of ``paths``."""
    refused, problems = [], []
    for given in paths:
        path = Path(os.path.abspath(given))
        rel = os.path.relpath(Path(os.path.realpath(path.parent)) / path.name, root)
        try:
            mode = os.lstat(path).st_mode
            if stat.S_ISLNK(mode):
                data = os.fsencode(os.readlink(path))
            elif stat.S_ISREG(mode):
                data = path.read_bytes()
            else:
                raise _Failure("not a regular file")
        except FileNotFoundError:
            where, inner = root, rel
            if rel.startswith(".dev/") and checked_repo.own_dev(root):
                where, inner = root / ".dev", rel.removeprefix(".dev/")
            try:  # a tracked file that is gone was deleted, which is allowed
                _checked_git(where, "ls-files", "--error-unmatch", "--", inner)
            except _Failure:
                problems.append(f"{given}: no such file")
            continue
        except (OSError, _Failure) as error:
            problems.append(f"{given}: {error}")
            continue
        if line := _refusal(policy, rel, data, prefix=prefix):
            refused.append(line)
    return refused, problems


@evidence_group.command("check")
@click.option("--staged", is_flag=True, help="Check the index against HEAD.")
@click.option("--range", "span", metavar="A...B", help="Check every commit in it.")
@click.option("--files", is_flag=True, help="Check the work-tree bytes of PATHS.")
@click.option(
    "--exclude",
    multiple=True,
    metavar="REF",
    help="With --range: also leave out the commits REF has. Repeatable.",
)
@click.option(
    "--dev-root",
    is_flag=True,
    help="This repository holds what .dev/ holds: judge its root as .dev/.",
)
@click.argument("paths", nargs=-1)
def check_command(staged, span, files, exclude, dev_root, paths) -> None:
    """Refuse bulky evidence. Exits 0 to allow, 1 to refuse, 2 if it cannot decide.

    It also refuses a summary with a missing or wrong header in a package's artifacts
    folders and in .dev/implement/. A file counts as a summary there when it is a retry
    extras or attempt file, or has a line outside a code fence that starts
    "raw: .dev/evidence/", "summary: kind=" or "@@ raw ". No other file is noticed, and
    neither is one with a planning document's or a source file's name.
    """
    one = staged + (span is not None) + files == 1 and files == bool(paths)
    if not one or (exclude and span is None):
        _say("E-EVIDENCE-CHECK give one of --staged, --range A...B or --files PATH...")
        sys.exit(2)
    try:
        root = _checked_top() if files else _top()
        policy = _load_policy(root, checked=files)
        problems = []
        prefix = ".dev/" if dev_root else ""
        if files:
            refused, problems = _check_files(policy, root, paths, prefix)
        else:
            output = (
                _git(root, "diff", "--cached", *_RAW)
                if staged
                else _range_output(root, span, exclude)
            )
            refused = _check_changes(policy, root, output, prefix)
        for line in refused:
            _say(line, err=False)
        for problem in problems:
            _say(f"E-EVIDENCE-CHECK {problem}")
    except (Exception, KeyboardInterrupt) as error:  # never read as allow or refuse
        _say(f"E-EVIDENCE-CHECK {error!s}")
        sys.exit(2)
    sys.exit(2 if problems else 1 if refused else 0)
