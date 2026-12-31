"""The evidence spool: where the sanitized raw copy of a captured output is kept.

``.dev/evidence/<owner>/<stem>-<UTC>-<sha8>.<ext>``, ignored by git, never overwritten.
Order of work: staging file, sanitize, a record of the run's facts, publish the raw copy
by hard link (exclusive), and only then may the caller write the summary::

    with Capture(root, identity, stem="t6-gate", out=summary) as capture:
        if capture.orphan:  # an earlier run died before its summary: do not run again
            ...             # write an interrupted summary from the orphan record
        with capture.open_staging() as sink:  # or capture.import_file(path)
            sink.write(output)
        staged = capture.sanitize()           # read it here to decide the result
        record = capture.publish(argv=argv, exit_code=0, result="pass")

Leaving the block without ``publish`` puts an imported file back where it was and deletes
output staged through ``open_staging``. A failure raises ``SpoolError`` or ``OSError``; the caller must then write no summary.
"""

from __future__ import annotations

import errno
import hashlib
import json
import os
import re
import stat
import subprocess
import uuid
from collections.abc import Sequence
from dataclasses import asdict, dataclass, replace
from datetime import datetime, timezone
from pathlib import Path

from superclaude.cli.dev_submodule import FETCH_HINT, dev_unfetched
from superclaude.cli.engine.atomic import fsync_dir as _fsync_dir
from superclaude.cli.evidence import checked_repo
from superclaude.cli.evidence.secrets import Sanitized, redact, sanitize

SPOOL = ".dev/evidence"
CONFLICT = "E-EVIDENCE-CONFLICT"
_NAME = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
_EXT = re.compile(r"[a-z0-9]{1,8}")


class SpoolError(Exception):
    """A refused capture; ``code`` names the reason."""

    def __init__(self, code: str, detail: str = ""):
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code


@dataclass(frozen=True)
class Identity:
    """What makes two captures the same one; a new execution needs a new identity."""

    owner: str
    task_start: str
    attempt: str
    kind: str
    output: str  # the logical output, such as the summary's repo-relative path

    def key(self) -> str:
        return hashlib.sha256(
            json.dumps(list(asdict(self).values())).encode()
        ).hexdigest()


@dataclass(frozen=True)
class Record:
    """One published raw copy and the facts of the run that made it."""

    path: str  # repo-relative, as the summary's ``raw:`` line names it
    sha256: str
    bytes: int
    lines: int
    redactions: int | None
    argv: tuple[str, ...]
    exit_code: int | None
    result: str
    complete: bool
    out: str  # the summary, relative to the root
    reused: bool = False  # True: leave the summary at ``out`` as it is


def _no_symlink(path: Path, root: Path) -> None:
    """Refuse a symlink anywhere in ``path`` (below ``root`` when it is under it)."""
    if path.is_relative_to(root):
        current, parts = root, path.relative_to(root).parts
    else:
        current, parts = Path(path.anchor), path.parts[1:]
    for part in parts:
        current /= part
        if current.is_symlink():
            raise SpoolError("symlink", str(current))


def _create(path: Path):
    """A new private file; an existing one is never opened."""
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC
    return os.fdopen(os.open(path, flags, 0o600), "wb")


def _file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:  # hashlib.file_digest needs Python 3.11
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


class Capture:
    """One writer of one identity; see the module text for the call order."""

    def __init__(
        self,
        root: Path | str,
        identity: Identity,
        *,
        stem: str,
        out: Path | str,
        ext: str = "log",
        throwaway: bool = False,
    ):
        """``throwaway``: the attempt id was made up for this run, so nobody can ask for the
        identity again; its record and lock are not kept once they can serve no recovery."""
        self.throwaway = throwaway
        self.root = Path(root).resolve()
        self.identity, self.stem, self.ext = identity, stem, ext
        self.out = Path(os.path.abspath(out))
        self.dir = self.root / SPOOL / identity.owner
        self.staging = self.dir / ".staging"
        self.orphan: Record | None = None
        self._lock: int | None = None
        self._raw: Path | None = None
        self._clean: Path | None = None
        self._source: tuple[Path, int] | None = None
        self._facts: Sanitized | None = None
        self._published = False

    def __enter__(self) -> Capture:
        # These shapes hold no separator and no leading dot, so with no symlink on the
        # way every path built from them stays under the spool.
        for name in (self.identity.owner, self.stem):
            if not _NAME.fullmatch(name):
                raise SpoolError("bad-spool-name", repr(name))
        if not _EXT.fullmatch(self.ext):
            raise SpoolError("bad-spool-name", repr(self.ext))
        marker = self.root / SPOOL / ".gitignore"
        # before any write: a file in an unfetched submodule would block the later fetch
        if dev_unfetched(self.root):
            raise SpoolError("spool-not-ignored", FETCH_HINT)
        for path in (self.staging, marker, self.out):
            _no_symlink(path, self.root)
        self.staging.mkdir(parents=True, exist_ok=True, mode=0o700)
        try:
            with _create(marker) as handle:
                handle.write(b"*\n")
        except FileExistsError:
            pass
        for probe in (
            f"{self.stem}-00000000T000000Z-00000000.{self.ext}",
            ".staging/probe.raw",
        ):
            self._require_ignored(f"{SPOOL}/{self.identity.owner}/{probe}")
        self._take_lock()
        try:
            self.orphan = self._recover()
        except BaseException:
            os.close(self._lock)
            raise
        return self

    def __exit__(self, *exc) -> None:
        try:
            if not self._published:  # nothing unredacted may stay behind
                if self._clean:
                    self._clean.unlink(missing_ok=True)
                # Put an imported file back; link never overwrites a new file there.
                if self._source:
                    source, mode = self._source
                    os.chmod(self._raw, mode)
                    os.link(self._raw, source)
                    self._raw.unlink()
                elif self._raw:
                    self._raw.unlink(missing_ok=True)
        finally:
            try:
                if self.throwaway and not self._records():
                    (self.dir / f".{self.identity.key()}.lock").unlink(missing_ok=True)
            finally:
                os.close(self._lock)

    def forget(self, record: Record) -> None:
        """Drop the record of a throwaway run; call it only after the summary is written."""
        if self.throwaway:
            name = f".{self.identity.key()}.{Path(record.path).name}.json"
            (self.dir / name).unlink(missing_ok=True)

    def open_staging(self):
        """The private file that takes the raw output of a run."""
        self._raw = self.staging / f"{uuid.uuid4().hex}.raw"
        return _create(self._raw)

    def import_file(self, source: Path | str) -> None:
        """Move an existing regular file into staging by rename, never copy and delete."""
        source = Path(os.path.abspath(source))
        _no_symlink(source, self.root)
        if source.is_relative_to(self.root / SPOOL):
            raise SpoolError("bad-source", "already in the spool")
        mode = os.lstat(source).st_mode
        if not stat.S_ISREG(mode):
            raise SpoolError("not-regular", str(source))
        staged = self.staging / f"{uuid.uuid4().hex}.raw"
        try:
            os.rename(source, staged)
        except OSError as error:
            if error.errno != errno.EXDEV:
                raise
            raise SpoolError("cross-filesystem", str(source)) from error
        self._raw, self._source = staged, (source, stat.S_IMODE(mode))
        os.chmod(staged, 0o600)

    def sanitize(self) -> Path:
        """Write the redacted copy of the staged bytes, make it durable, return it."""
        if self._facts is None:
            self._clean = self._raw.with_suffix(".clean")
            with open(self._raw, "rb") as source, _create(self._clean) as target:
                self._facts = sanitize(source, target)
                target.flush()
                os.fsync(target.fileno())
        return self._clean

    def publish(
        self,
        *,
        argv: Sequence[str],
        exit_code: int | None,
        result: str,
        complete: bool = True,
    ) -> Record:
        """Publish the raw copy, or hand back the completed record of the same run."""
        clean = self.sanitize()
        facts = self._facts
        argv = tuple(redact(arg) for arg in argv)
        done = [r for r in self._records() if self._has_summary(r)]
        if done:
            first = done[0]
            if (first.sha256, first.argv, first.exit_code, first.result) != (
                facts.sha256,
                argv,
                exit_code,
                result,
            ):
                raise SpoolError(CONFLICT, f"differs from the capture at {first.path}")
            raw = self.root / first.path
            if not raw.exists():
                os.link(clean, raw)
            elif _file_sha256(raw) != first.sha256:
                raise SpoolError(CONFLICT, f"{first.path} was changed")
            record = replace(first, reused=True)
        elif self.orphan:
            raise SpoolError(CONFLICT, f"{self.orphan.path} has no summary yet")
        else:
            moment = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
            name = f"{self.stem}-{moment}-{facts.sha256[:8]}.{self.ext}"
            if os.path.lexists(self.dir / name):
                raise SpoolError("spool-name-taken", name)
            record = Record(
                path=f"{SPOOL}/{self.identity.owner}/{name}",
                argv=argv,
                exit_code=exit_code,
                result=result,
                complete=complete,
                out=os.path.relpath(self.out, self.root),
                **asdict(facts),
            )
            # The record goes first, so a raw copy is never left without its identity.
            saved = self._save(record)
            try:
                os.link(clean, self.dir / name)
            except OSError:
                saved.unlink(missing_ok=True)
                raise
        _fsync_dir(self.dir)
        self._published = True
        clean.unlink()
        self._raw.unlink()
        return record

    def _require_ignored(self, rel: str) -> None:
        where = self.root
        if rel.startswith(".dev/") and checked_repo.own_dev(where):
            # .dev is its own repository, and only it answers for its paths
            where, rel = where / ".dev", rel.removeprefix(".dev/")
        command = checked_repo.command(where)
        check = command and subprocess.run(
            [*command, "check-ignore", "-q", "--", rel],
            capture_output=True,
            env=checked_repo.environment(),
        )
        if not check or check.returncode != 0:
            raise SpoolError("spool-not-ignored", rel)

    def _take_lock(self) -> None:
        # A kernel lock on the file, so a writer that dies never blocks its recovery.
        import fcntl  # not at module level: the command line must import off Linux

        path = self.dir / f".{self.identity.key()}.lock"
        flags = os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_CLOEXEC
        self._lock = os.open(path, flags, 0o600)
        try:
            fcntl.flock(self._lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            os.close(self._lock)
            raise SpoolError("spool-busy", "this capture is already running") from error

    def _save(self, record: Record) -> Path:
        path = self.dir / f".{self.identity.key()}.{Path(record.path).name}.json"
        data = asdict(record)
        del data["reused"]
        temp = self.staging / f"{uuid.uuid4().hex}.json"
        with _create(temp) as handle:
            handle.write(json.dumps(data).encode("ascii"))
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp, path)
        _fsync_dir(self.dir)
        return path

    def _records(self) -> list[Record]:
        records = []
        for path in sorted(self.dir.glob(f".{self.identity.key()}.*.json")):
            data = json.loads(path.read_bytes())
            records.append(Record(**{**data, "argv": tuple(data["argv"])}))
        return records

    def _has_summary(self, record: Record) -> bool:
        """The summary is the publication marker: it names this raw copy."""
        try:
            text = (self.root / record.out).read_bytes()
        except OSError:
            return False
        pointer = f"raw: {record.path} sha256={record.sha256} ".encode()
        return any(line.startswith(pointer) for line in text.split(b"\n"))

    def _recover(self) -> Record | None:
        """A raw copy with no summary is an interrupted run with no known exit code."""
        records = self._records()
        if any(self._has_summary(r) for r in records):
            return None
        orphans = [r for r in records if (self.root / r.path).is_file()]
        if not orphans:
            return None
        if len(orphans) > 1:
            names = ", ".join(r.path for r in orphans)
            raise SpoolError(CONFLICT, f"several raw copies without a summary: {names}")
        orphan = orphans[0]
        if _file_sha256(self.root / orphan.path) != orphan.sha256:
            raise SpoolError(CONFLICT, f"{orphan.path} was changed")
        orphan = replace(
            orphan,
            exit_code=None,
            result="interrupted",
            complete=False,
            out=os.path.relpath(self.out, self.root),
        )
        self._save(orphan)
        return orphan
