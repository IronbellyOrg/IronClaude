"""Capture a generated output through the real spool and check its summary."""

from __future__ import annotations

import hashlib
import importlib.util
import itertools
import re
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from superclaude.cli.evidence.spool import Capture, Identity
from superclaude.cli.evidence.summarize import BYTE_LIMIT, LINE_LIMIT, summarize

from .cli_repo import repo_fixture  # noqa: F401  (the ``repo`` fixture)

ROOT = Path(__file__).resolve().parents[2]


def _guard():
    path = ROOT / "src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py"
    spec = importlib.util.spec_from_file_location("vcs_evidence_by_path", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


GUARD = _guard()


def raw_lines(data: bytes) -> list[bytes]:
    """The raw lines as a summary must copy them."""
    lines = data.split(b"\n")
    ended = [True] * (len(lines) - 1) + [False]
    if lines[-1] == b"":
        del lines[-1], ended[-1]
    return [
        (line[:-1] if end and line.endswith(b"\r") else line).replace(b"\r", b"\\r")
        for line, end in zip(lines, ended)
    ]


def blocks(text: bytes) -> list[tuple[int, int, str, list[bytes]]]:
    lines = text[:-1].split(b"\n")
    found, at = [], 0
    while at < len(lines):
        match = re.fullmatch(rb"@@ raw (\d+)-(\d+) sha256=([0-9a-f]{64})", lines[at])
        at += 1
        if match:
            first, last = int(match[1]), int(match[2])
            size = last - first + 1
            found.append((first, last, match[3].decode(), lines[at : at + size]))
            at += size
    return found


def kept(text: bytes) -> list[bytes]:
    """Every copied raw line of a summary."""
    return [line for *_, lines in blocks(text) for line in lines]


def _notes(text: bytes) -> list[bytes]:
    """The lines after the header and the last copied block."""
    lines = text[:-1].split(b"\n")
    at = next(i for i, line in enumerate(lines) if line.startswith(b"raw: ")) + 1
    while at < len(lines):
        match = re.fullmatch(rb"@@ raw (\d+)-(\d+) sha256=[0-9a-f]{64}", lines[at])
        if not match:
            break
        at += int(match[2]) - int(match[1]) + 2
    return lines[at:]


def _check_counts(text: bytes, header: dict, total: int) -> None:
    """The kept, cut and elided counts add up to the raw line total."""
    printed = {n for first, last, *_ in blocks(text) for n in range(first, last + 1)}
    assert header["kept"] == len(printed) == len(kept(text))
    assert header["of"] == total
    notes = _notes(text)
    if notes == [b"error: the header and the outcome line do not fit; see raw"]:
        return
    cut = elided = 0
    for line in notes:
        if found := re.fullmatch(rb"@@ cut (\d+) lines; see raw", line):
            cut = int(found[1])
        else:
            found = re.fullmatch(rb"failures-elided: (\d+) raw: (\d+)-(\d+)", line)
            assert found, line
            elided, first, last = map(int, found.groups())
            assert 1 <= first <= last <= total
            assert not {first, last} & printed
    if header["truncated"]:
        assert len(printed) + cut + elided == total
    else:
        assert not notes


def _check(text: bytes, data: bytes) -> dict:
    assert text.count(b"\n") <= LINE_LIMIT and len(text) <= BYTE_LIMIT
    assert text.endswith(b"\n") and not text.endswith(b"\n\n")
    header = GUARD.parse_summary_header(text.decode("utf-8", "surrogateescape"))
    assert isinstance(header, dict), header
    assert header["sha256"] == hashlib.sha256(data).hexdigest()
    assert header["bytes"] == len(data)
    raw = raw_lines(data)
    if header["kind"] != "prompt":
        _check_counts(text, header, len(raw))
    for first, last, digest, lines in blocks(text):
        assert lines == raw[first - 1 : last]
        assert digest == hashlib.sha256(b"".join(x + b"\n" for x in lines)).hexdigest()
    path = ".dev/tasks/to-do/pkg/artifacts/t1-lc1.md"
    fact = GUARD.Fact(path, text.decode("utf-8", "replace"), len(text))
    assert GUARD.decide(fact) == GUARD.Allow()
    return header


@pytest.fixture
def capture(tmp_path: Path):
    repo = tmp_path.resolve() / "repo"
    repo.mkdir()
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    number = itertools.count()

    def run(kind, data, *, exit_code=0, argv=("make", "test"), **options):
        n = next(number)
        identity = Identity("TASK-1", "start", str(n), kind, "out.md")
        with Capture(repo, identity, stem=f"t{n}", out=repo / "out.md") as spool:
            with spool.open_staging() as sink:
                sink.write(data)
            staged = spool.sanitize()
            summary = summarize(kind, staged, argv=argv, exit_code=exit_code, **options)
            record = spool.publish(
                argv=argv,
                exit_code=exit_code,
                result=summary.result,
                complete=summary.complete,
            )
        raw = repo / record.path
        text = summary.render(record)
        again = summarize(kind, raw, argv=argv, exit_code=exit_code, **options)
        assert again.render(record) == text  # the same bytes give the same summary
        return SimpleNamespace(
            text=text,
            header=_check(text, raw.read_bytes()),
            record=record,
            kept=kept(text),
        )

    return run
