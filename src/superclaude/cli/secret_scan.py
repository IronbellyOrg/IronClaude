"""``superclaude secret-scan``: the offline secret scan of /sc:auggie-review.

``collect`` is the only producer of saved review inputs: it runs ``git`` itself, holds
what it reads in memory, masks it, and only then writes. ``outputs`` checks what the
review wrote. No value is printed, logged or saved, only path, line and rule id.
The scanner is the Kingfisher library (optional extra ``secret-scan``); its program is
never run and a found value is never checked against its provider.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

import click

from superclaude.cli.evidence.secrets import redact

# Exit codes; click itself uses 2 for a usage error.
FAILED_GIT = 1
NOT_AVAILABLE, FAILED, INCOMPLETE, HITS, CHANGED = 3, 4, 5, 6, 7
_EXIT = {"completed": 0, "not available": NOT_AVAILABLE, "failed": FAILED}
_EXIT["incomplete"] = INCOMPLETE
_MAX_BYTES = 16 * 1024 * 1024
_SEARCH_LIMIT = 256 * 1024
_BATCH_BYTES = 64 * 1024 * 1024
_SWEEP_BYTES = 1024 * 1024 * 1024
_NAME = re.compile(r"[A-Za-z0-9._/@+ -]+")
_MASK = b"[REDACTED]"
_UNSCANNED = b"[NOT SCANNED]"
_NOTICE = b"This file was removed by the secret scan: it held a detected value.\n"
_HUNK = re.compile(rb"^@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@")


def _load_scanner():
    """A function ``bytes -> [(start, end, line, rule)]``, or None without the library."""
    try:
        from kingfisher_sdk import Scanner

        scanner = Scanner(max_input_bytes=_MAX_BYTES)
    except Exception:  # no library, or one that cannot start
        return None

    def scan(data: bytes) -> list[tuple[int, int, int, str]]:
        found = (finding.to_dict() for finding in scanner.scan(data))
        return [
            (
                item["location"]["start_offset"],
                item["location"]["end_offset"],
                item["location"]["line"],
                item["rule_id"],
            )
            for item in found
        ]

    return scan


# Settings that would change the output's shape or start a program.
_SETTINGS = (
    "core.fsmonitor=false",
    "core.quotePath=false",
    "color.ui=never",
    "diff.suppressBlankEmpty=false",
    "diff.relative=false",
    "diff.submodule=short",
    "grep.column=false",
    "diff.interHunkContext=0",
)


def _git(
    *args: str,
    ok: tuple[int, ...] = (0,),
    extra: tuple[str, ...] = (),
    data: bytes | None = None,
    limit: int = 0,
) -> bytes:
    """``git`` output; no external diff, text converter or monitor program runs.

    With ``limit``, output over that many bytes is refused and never all held.
    """
    command = ["git"]
    for setting in (*_SETTINGS, *extra):
        command += ["-c", setting]
    if limit:
        quiet = subprocess.DEVNULL
        with subprocess.Popen([*command, *args], stdout=-1, stderr=quiet) as running:
            output = running.stdout.read(limit + 1)
            if len(output) > limit:
                running.kill()
                click.echo(f"secret-scan: git {args[0]} output is too large", err=True)
                raise SystemExit(FAILED_GIT)
        code = running.returncode
    else:
        done = subprocess.run([*command, *args], capture_output=True, input=data)
        output, code = done.stdout, done.returncode
    if code not in ok:
        click.echo(f"secret-scan: git {args[0]} failed", err=True)
        raise SystemExit(FAILED_GIT)
    return output


def _no_filters() -> tuple[str, ...]:
    """Settings that switch off every clean or process filter of a work tree diff."""
    names = _git("config", "--name-only", "--get-regexp", r"^filter\.", ok=(0, 1))
    drivers = {name.rsplit(".", 1)[0] for name in _text(names).split("\n") if name}
    return tuple(
        f"{driver}.{key}"
        for driver in sorted(drivers)
        for key in ("clean=", "process=", "required=false")
    )


_DIFF = (
    "diff",
    "--no-ext-diff",
    "--no-textconv",
    "--no-color",
    "--src-prefix=a/",
    "--dst-prefix=b/",
)


def _text(raw: bytes) -> str:
    return raw.decode("utf-8", "surrogateescape")


def _lines(data: bytes) -> list[bytes]:
    return data.split(b"\n")


def _mask_spans(data: bytes, spans: list[tuple[int, int]]) -> bytes:
    """``data`` with the byte spans replaced; every line break stays."""
    merged: list[list[int]] = []
    for start, end in sorted(spans):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    out, at = [], 0
    for start, end in merged:
        parts = data[start:end].split(b"\n")
        kept = [_MASK + (b"\r" if part.endswith(b"\r") else b"") for part in parts]
        out += [data[at:start], b"\n".join(kept)]
        at = end
    return b"".join(out) + data[at:]


def _variants(value: bytes) -> set[bytes]:
    """The forms a value may be copied in: whole, by line, and JSON escaped."""
    forms = {value}
    lines = [line.strip() for line in value.split(b"\n")]
    if len(lines) > 1:
        # A short line is matched only as a whole line; see ``_replace_values``.
        forms |= {line if len(line) >= 8 else b"\n" + line for line in lines if line}
    forms |= {json.dumps(_text(form))[1:-1].encode("ascii") for form in set(forms)}
    return {form for form in forms if form}


def _replace_values(data: bytes, values: set[bytes]) -> bytes:
    spans = []
    short = {value[1:] for value in values if value.startswith(b"\n")}
    for value in values:
        if value.startswith(b"\n"):
            continue
        at = data.find(value)
        while at >= 0:
            spans.append((at, at + len(value)))
            at = data.find(value, at + 1)
    start = 0
    for line in _lines(data) if short else []:
        if line.strip() in short:
            at = start + line.index(line.strip())
            spans.append((at, at + len(line.strip())))
        start += len(line) + 1
    return _mask_spans(data, spans) if spans else data


def _redact_line(line: bytes) -> bytes:
    """The extra safeguard, one line at a time, so no key header blanks later text."""
    return redact(_text(line)).encode("utf-8", "surrogateescape")


def _write(path: Path, data: bytes) -> None:
    """Write whole or not at all."""
    handle, temporary = tempfile.mkstemp(dir=path.parent, prefix=".scan-")
    try:
        with os.fdopen(handle, "wb") as out:
            out.write(data)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def _committed_blobs(specs: list[str]):
    """Each spec's bytes in order, or None when it is not a file of allowed size.

    Sizes are asked first, so no oversized file is read and one batch at most is held.
    """
    if not specs:
        return
    asked = "".join(f"{s}\n" for s in specs).encode("utf-8", "surrogateescape")
    batches: list[list[bytes | None]] = [[]]
    total = swept = 0
    for row in _git("cat-file", "--batch-check", data=asked).split(b"\n")[: len(specs)]:
        fields = row.split()
        oid = None
        # "<oid> blob <size>"; a missing spec or a submodule is neither.
        if len(fields) == 3 and fields[1] == b"blob" and fields[2].isdigit():
            size = int(fields[2])
            if size <= _MAX_BYTES:
                if total and total + size > _BATCH_BYTES:
                    batches.append([])
                    total = 0
                oid, total = fields[0], total + size
                swept += size
        batches[-1].append(oid)
    # Every path counts, so one file repeated under many names cannot run for ever.
    if swept > _SWEEP_BYTES:
        click.echo("secret-scan: the reviewed version is too large to scan", err=True)
        raise SystemExit(FAILED_GIT)
    for batch in batches:
        wanted = b"".join(oid + b"\n" for oid in batch if oid)
        raw = _git("cat-file", "--batch", data=wanted) if wanted else b""
        at = 0
        for oid in batch:
            if not oid:
                yield None
                continue
            end = raw.index(b"\n", at)
            size = int(raw[at:end].split()[2])
            yield raw[end + 1 : end + 1 + size]
            at = end + size + 2


class _Run:
    """One ``collect`` call: the range, the report so far and the values in memory."""

    def __init__(self, evidence: Path, report: Path, head: str, base: str):
        real = evidence.resolve()
        if not any(
            a == ".dev" and b == "evidence" for a, b in zip(real.parts, real.parts[1:])
        ):
            raise click.UsageError("--evidence must be inside a .dev/evidence folder")
        self.evidence, self.report_path = evidence, report
        self.head, self.base = head, base
        self.root = Path(_text(_git("rev-parse", "--show-toplevel")).strip())
        if base:
            self.base = _text(_git("merge-base", base, head or "HEAD")).strip()
        old = json.loads(report.read_bytes()) if report.exists() else {}
        self.fingerprints: dict[str, str] = old.get("fingerprints", {})
        self.hits = {tuple(hit) for hit in old.get("hits", [])}
        self.expected = set(old.get("expected", []))
        # The files in the diff or a copy: only their hits are findings.
        self.reviewed = set(old.get("reviewed", []))
        self.unscanned = set(old.get("unscanned", []))
        self.states = {old["state"]} if old else set()
        self.scan = _load_scanner()
        if self.scan is None:
            self.states.add("not available")
        self.values: set[bytes] = set()
        self.masked: dict[str, list[bytes]] = {}  # "side:path" -> lines
        self.blank: set[str] = set()  # keys whose lines are placeholders
        self.filters = () if head else _no_filters()
        self.added, self.removed = self._changed_lines()
        for key in list(self.fingerprints):
            self.source(*key.split(":", 1), expected=False)
        if not old:
            self._sweep()

    # -- the reviewed sources -------------------------------------------------

    def _range(self) -> list[str]:
        if self.head:
            return [self.base, self.head]
        return ["--merge-base", self.base]

    def diff_output(self, *options: str) -> bytes:
        command = (*_DIFF, *options, *self._range())
        return _git(*command, extra=self.filters, limit=_BATCH_BYTES)

    def _tree(self) -> list[str]:
        """Every file of the reviewed version."""
        if self.head:
            raw = _git("-C", str(self.root), "ls-tree", "-r", "-z", self.head)
            return [
                _text(row.split(b"\t", 1)[1])
                for row in raw.split(b"\0")
                if row and row.split()[1] == b"blob"
            ]
        options = ["-z", "--cached", "--others", "--exclude-standard"]
        raw = _git("-C", str(self.root), "ls-files", *options)
        return [_text(path) for path in raw.split(b"\0") if path]

    def _changed(self) -> list[str]:
        if not self.base:
            return []
        raw = self.diff_output("--name-only", "-z", "--no-renames")
        return [_text(path) for path in raw.split(b"\0") if path]

    def _sweep(self) -> None:
        """Before anything is saved, learn every value the review could show.

        A value may be detected in one file and stand bare in another, so the first
        call scans the whole reviewed version, not only what it saves. Files with a
        hit are remembered and scanned again by later calls.
        """
        if self.scan is None:
            return
        changed = self._changed()
        under_dev = bool(changed) and all(p.startswith(".dev/") for p in changed)
        wanted = [("old", path) for path in changed if "\n" not in path]
        wanted += [
            ("new", path)
            for path in self._tree()
            if "\n" not in path
            and (under_dev or path in changed or not path.startswith(".dev/"))
        ]
        blobs = self._blobs(wanted)
        done: dict[str, list] = {}  # the same content under another name
        for (side, path), data in zip(wanted, blobs):
            key = f"{side}:{path}"
            if data is None or key in self.fingerprints:
                continue
            digest = hashlib.sha256(data).hexdigest()
            if digest not in done:
                done[digest] = []  # also when the scan raises: one try per content
                try:
                    done[digest] = self.scan(data)
                except Exception as error:
                    click.echo(f"secret-scan: {path}: {type(error).__name__}", err=True)
                    self.states.add("failed")
            if found := done[digest]:
                self.fingerprints[key] = digest
                self._learn(data, side, path, found)

    def _blobs(self, wanted):
        """The bytes of each wanted file, read from commits in size-bounded batches."""
        committed = _committed_blobs(
            [
                f"{self.base if side == 'old' else self.head}:{path}"
                for side, path in wanted
                if side == "old" or self.head
            ]
        )
        for side, path in wanted:
            if side == "new" and not self.head:
                yield self._read(side, path)
            else:
                yield next(committed)

    def _learn(self, data: bytes, side: str, path: str, found) -> None:
        for start, end, line, rule in found:
            self.values |= _variants(data[start:end])
            last = line + data[start:end].rstrip(b"\n").count(b"\n")
            self.hits.add((path, side, line, rule, last))

    def _changed_lines(self):
        added: set[tuple[str, int]] = set()
        removed: set[tuple[str, int]] = set()
        if not self.base:
            return added, removed
        old_path = new_path = ""
        old_line = new_line = 0
        in_hunk = False
        for line in _lines(self.diff_output("-U0")):
            if line.startswith(b"diff --git "):
                in_hunk = False
            elif not in_hunk and line.startswith(b"--- "):
                old_path = _text(line[4:].rstrip(b"\t"))[2:]
            elif not in_hunk and line.startswith(b"+++ "):
                new_path = _text(line[4:].rstrip(b"\t"))[2:]
            elif match := _HUNK.match(line):
                old_line, new_line, in_hunk = int(match[1]), int(match[2]), True
            elif in_hunk and line.startswith(b"+"):
                added.add((new_path, new_line))
                new_line += 1
            elif in_hunk and line.startswith(b"-"):
                removed.add((old_path, old_line))
                old_line += 1
        return added, removed

    def _read(self, side: str, path: str) -> bytes | None:
        """The bytes of one side of a file, or None when it may not be read."""
        if side == "old" or self.head:
            revision = self.base if side == "old" else self.head
            spec = f"{revision}:{path}"
            # A submodule entry names a commit this repository may not even hold.
            if _git("cat-file", "-t", spec, ok=(0, 128)).strip() != b"blob":
                return None
            if int(_git("cat-file", "-s", spec)) > _MAX_BYTES:
                return None
            return _git("cat-file", "blob", spec)
        target = self.root / path
        try:
            if not target.resolve().is_relative_to(self.root.resolve()):
                return None
            info = os.lstat(target)
            if not stat.S_ISREG(info.st_mode) or info.st_size > _MAX_BYTES:
                return None
            return target.read_bytes()
        except OSError:
            return None

    def source(self, side: str, path: str, expected: bool = True) -> list[bytes]:
        """The masked lines of one file; a placeholder per line when not scanned."""
        key = f"{side}:{path}"
        if expected:
            self.expected.add(key)
        if key in self.masked:
            # Loaded before the review expected it: it still counts as not scanned.
            if expected and key in self.blank:
                self.unscanned.add(key)
                self.states.add("incomplete")
            return self.masked[key]
        data = self._read(side, path)
        seen = hashlib.sha256(data or b"").hexdigest()
        if self.fingerprints.get(key, seen) != seen:
            click.echo(f"secret-scan: {path} changed during the review", err=True)
            raise SystemExit(CHANGED)
        self.fingerprints[key] = seen
        # A file with an unusual name is not reviewed, but its values still count.
        usual = _NAME.fullmatch(path) is not None
        found = None
        reviewed = key in self.expected
        if reviewed and (data is None or not usual):
            self.states.add("incomplete")
        if data is not None and self.scan is not None:
            try:
                found = self.scan(data)
            except Exception as error:  # the message may quote the file
                click.echo(f"secret-scan: {path}: {type(error).__name__}", err=True)
                self.states.add("failed")
        if found is not None:
            self._learn(data, side, path, found)
        if found is None or not usual:
            self.blank.add(key)
            if reviewed:
                self.unscanned.add(key)
            # One placeholder per line, so line numbers still point at the file.
            rows = _lines(data) if data is not None else [b"?"]
            last = [_UNSCANNED] if rows[-1] else [b""]
            self.masked[key] = [_UNSCANNED] * (len(rows) - 1) + last
            return self.masked[key]
        self.unscanned.discard(key)
        spans = [(start, end) for start, end, _, _ in found]
        self.masked[key] = _lines(_mask_spans(data, spans))
        return self.masked[key]

    def line(self, side: str, path: str, number: int, shown: bool = False) -> bytes:
        lines = self.source(side, path)
        if not shown:  # a row of the name search is shown, not reviewed
            self.reviewed.add(f"{side}:{path}")
        if not 0 < number <= len(lines):
            return _UNSCANNED
        # Before a diff marker or ``name:number:`` goes in front of the row.
        return _replace_values(lines[number - 1], self.values)

    def safe(self, data: bytes) -> bytes:
        data = _replace_values(data, self.values)
        return b"\n".join(_redact_line(line) for line in _lines(data))

    # -- the saved inputs -----------------------------------------------------

    def diff(self) -> bytes:
        if not self.base:
            raise click.UsageError("a diff needs --base")
        out: list[bytes] = []
        old_path = new_path = ""
        old_line = new_line = 0
        in_hunk = False
        for line in _lines(self.diff_output()):
            if line.startswith(b"diff --git "):
                in_hunk = False
            elif not in_hunk and line.startswith(b"--- "):
                old_path = _text(line[4:].rstrip(b"\t"))[2:]
            elif not in_hunk and line.startswith(b"+++ "):
                new_path = _text(line[4:].rstrip(b"\t"))[2:]
            elif match := _HUNK.match(line):
                old_line, new_line, in_hunk = int(match[1]), int(match[2]), True
                line = match[0]  # the text after the header quotes the file
            elif in_hunk and line[:1] == b"+":
                line = b"+" + self.line("new", new_path, new_line)
                new_line += 1
            elif in_hunk and line[:1] == b"-":
                line = b"-" + self.line("old", old_path, old_line)
                old_line += 1
            elif in_hunk and line[:1] == b" ":
                line = b" " + self.line("new", new_path, new_line)
                old_line, new_line = old_line + 1, new_line + 1
            out.append(line)
        # Values found in a later file may also stand in an earlier line.
        return self.safe(b"\n".join(out))

    def copies(self, paths: Path) -> list[tuple[str, bytes]]:
        """``(manifest line, content)`` for each listed file."""
        # After the highest number: a count would reuse one when a copy is gone.
        taken = self.evidence.glob("[0-9][0-9][0-9][0-9].txt")
        number = max((int(copy.stem) for copy in taken), default=0)
        wanted = []
        for row in paths.read_text("utf-8", "surrogateescape").splitlines():
            status, _, path = row.partition("\t")
            path = path or status  # a snapshot list may hold bare paths
            old = status == "D" and bool(self.base)
            revision = (self.base if old else self.head) or "worktree"
            wanted.append(("old" if old else "new", path, revision))
        self.reviewed |= {f"{side}:{path}" for side, path, _ in wanted}
        sources = [(self.source(side, path), path, rev) for side, path, rev in wanted]
        result = []
        for lines, path, revision in sources:
            number += 1
            name = f"{number:04d}.txt"
            content = self.safe(b"\n".join(lines))
            result.append((f"{name}\t{revision}\t{path}\n", content))
        return result

    def search(self, names: Path) -> bytes:
        # .dev/ is left out, unless every reviewed file is under it.
        reviewed = [key.split(":", 1)[1] for key in self.reviewed]
        under_dev = bool(reviewed) and all(p.startswith(".dev/") for p in reviewed)

        def grep(context: int) -> bytes:
            command = ["grep", "--no-textconv", "-I", "-z", "-n", "-w", "-F"]
            command += ["-C", str(context), "-f", str(names.resolve())]
            command += [self.head] if self.head else ["--untracked"]
            command += ["--", "."] + ([] if under_dev else [":(exclude).dev"])
            return _git("-C", str(self.root), *command, ok=(0, 1))

        raw = grep(10)
        if len(raw) > _SEARCH_LIMIT:
            raw = grep(0)
        out: list[bytes] = []
        for row in _lines(raw):
            if row.count(b"\0") < 2:
                out.append(row)
                continue
            name, number, _ = row.split(b"\0", 2)
            path = _text(name)
            if self.head:
                path = path.partition(":")[2]
            text = self.line("new", path, int(number), shown=True)
            out.append(name + b":" + number + b":" + text)
        return self.safe(b"\n".join(out))

    # -- the report -------------------------------------------------------------

    def state(self) -> str:
        if self.unscanned:
            self.states.add("incomplete")
        for state in ("not available", "failed", "incomplete"):
            if state in self.states:
                return state
        return "completed"

    def label(self, path: str, side: str, line: int, last: int) -> str:
        """By every line of the value: its first line alone may be unchanged."""
        if side == "new" and not self.base:
            return "file"
        changed, name = (
            (self.removed, "removed") if side == "old" else (self.added, "added")
        )
        touched = any((path, at) in changed for at in range(line, last + 1))
        return name if touched else "context"

    def save(self) -> str:
        state = self.state()
        report = {
            "state": state,
            "expected": sorted(self.expected),
            "reviewed": sorted(self.reviewed),
            "scanned": sorted(self.expected - self.unscanned),
            "unscanned": sorted(self.unscanned),
            "fingerprints": self.fingerprints,
            "hits": sorted(self.hits),
            "findings": [
                {
                    "path": path,
                    "line": line,
                    "rule": rule,
                    "label": self.label(path, side, line, last),
                }
                for path, side, line, rule, last in sorted(self.hits)
                if f"{side}:{path}" in self.reviewed
                # A removed-side hit on unchanged lines is the new side's hit again.
                and (side == "new" or self.label(path, side, line, last) == "removed")
            ],
        }
        _write(self.report_path, (json.dumps(report, indent=1) + "\n").encode())
        return state


def _finish(run: _Run, state: str) -> None:
    click.echo(f"secret-scan: {state}, {len(run.hits)} hit(s)")
    raise SystemExit(_EXIT[state])


@click.group(name="secret-scan")
def secret_scan_group() -> None:
    """Offline secret scan for /sc:auggie-review."""


@secret_scan_group.command()
def check() -> None:
    """Say whether the scanner library is usable."""
    if _load_scanner() is None:
        click.echo("secret-scan: not available")
        raise SystemExit(NOT_AVAILABLE)
    click.echo("secret-scan: available")


_DIRECTORY = click.Path(exists=True, file_okay=False, path_type=Path)
_FILE = click.Path(exists=True, dir_okay=False, path_type=Path)


@secret_scan_group.command()
@click.argument("what", type=click.Choice(["diff", "copies", "search"]))
@click.option("--evidence", required=True, type=_DIRECTORY)
@click.option("--report", required=True, type=click.Path(path_type=Path))
@click.option("--head", default="", help="Reviewed commit; without it the work tree.")
@click.option("--base", default="", help="Base commit; without it a snapshot.")
@click.option("--list", "paths", type=_FILE, help="copies: status<TAB>path lines.")
@click.option("--names", type=_FILE, help="search: one name per line.")
@click.option("--out", default="", help="File name inside the evidence folder.")
def collect(what, evidence, report, head, base, paths, names, out):
    """Read with git, mask in memory, then write one kind of review input."""
    if (what == "copies" and not paths) or (what == "search" and not names):
        raise click.UsageError("copies needs --list, search needs --names")
    if out and Path(out).name != out:
        raise click.UsageError("--out is a plain file name")
    run = _Run(evidence, report, head, base)
    if what == "copies":
        manifest = run.evidence / "manifest.tsv"
        rows = manifest.read_bytes() if manifest.exists() else b""
        for row, content in run.copies(paths):
            _write(run.evidence / row.split("\t")[0], content)
            rows += row.encode("utf-8", "surrogateescape")
        _write(manifest, rows)
    else:
        if what == "diff":
            name = out or "diff.patch"
            raw = run.diff_output() if run.base else b""
            content = run.diff()
            # The review compares these two marks to see a change made meanwhile.
            _write(
                run.evidence / f"{name}.sha256",
                (hashlib.sha256(raw).hexdigest() + "\n").encode(),
            )
        else:
            name = out or "name-search.txt"
            content = run.search(names)
        _write(run.evidence / name, content)
    _finish(run, run.save())


@secret_scan_group.command()
@click.option("--dir", "folder", required=True, type=_DIRECTORY)
@click.option(
    "--wrote",
    multiple=True,
    type=click.Path(path_type=Path),
    help="A file this run wrote; only these may be replaced.",
)
def outputs(folder: Path, wrote: tuple[Path, ...]) -> None:
    """Scan every file the review left; exit 0 only when all were clean."""
    scan = _load_scanner()
    if scan is None:
        click.echo("secret-scan: not available")
        raise SystemExit(NOT_AVAILABLE)
    own = {path.resolve() for path in wrote}
    code = 0

    def unlisted(error: OSError) -> None:
        nonlocal code
        click.echo(f"not scanned: {error.filename} ({type(error).__name__})")
        code = code or INCOMPLETE

    for parent, folders, files in os.walk(folder, onerror=unlisted):
        links = [name for name in folders if Path(parent, name).is_symlink()]
        for name in sorted(files + links):
            path = Path(parent, name)
            try:
                if path.is_symlink() or not path.is_file():
                    raise OSError("not a plain file")
                found = scan(path.read_bytes())
            except Exception as error:
                click.echo(f"not scanned: {path} ({type(error).__name__})")
                code = code or INCOMPLETE
                continue
            if found:
                code = HITS
                if path.resolve() in own:
                    _write(path, _NOTICE)
                    click.echo(f"removed: {path}")
                else:
                    click.echo(f"hit, file unchanged: {path}")
    click.echo("secret-scan: outputs " + ("clean" if not code else "NOT clean"))
    sys.exit(code)
