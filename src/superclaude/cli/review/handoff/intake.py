"""Log intake for /sc:handoff: capture, reduce, redact (design section 5.4 C4,
MR sections 2.3 stages 0 and 1 and 2.6 steps 1 to 4).

``capture`` fixes what part of a log this run covers. ``reduce`` writes
``frozen.jsonl``: one redacted, size-capped line per covered input line, with the
same line numbers, so a citation ``L<n>`` means the same line in both files.
``Reduced.records`` re-reads the covered bytes and yields the full decoded records
(no cut, no redaction) for the facts module; they are never written to a file or
sent to a model.
"""

from __future__ import annotations

import hashlib
import json
import os
from collections import Counter, deque
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from superclaude.cli.review.handoff.roles import Budget
from superclaude.cli.review.handoff.runstate import atomic_write
from superclaude.cli.review.handoff.safety import redact_text, scan_json_line

FROZEN_FILE = "frozen.jsonl"
SNIFF_LINES = 20
SNIFF_PERCENT = 90
LAST_PROMPTS = 5
STUB_TYPE_CHARS = 80
READ_BLOCK = 1 << 20
LABEL = "frozen"

UNREADABLE_LOG = "unreadable_log"
EMPTY_LOG = "empty_log"
NO_CONVERSATION = "no_conversation"
PREFIX_CHANGED = "prefix_changed"

THINKING_BLOCKS = ("thinking", "redacted_thinking")
TOOL_INPUT_KEYS = ("file_path", "command", "pattern", "description", "subagent_type")


class IntakeError(Exception):
    """The log cannot be used. ``reason`` is one of the reason words above."""

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


@dataclass(frozen=True)
class Capture:
    """What one run covers of a log (MR section 2.6 steps 1 and 2)."""

    path: str
    device: int
    inode: int
    mtime_ns: int
    captured_size: int
    covered_end: int
    pending_tail_bytes: int
    captured_sha256: str
    covered_sha256: str


@dataclass(frozen=True)
class Cut:
    """How many characters each kind of string keeps (head and tail)."""

    text_head: int = 4000
    text_tail: int = 2000
    result_head: int = 600
    result_tail: int = 600
    field: int = 800  # head only, for the kept keys of a tool input

    def scaled(self, factor: float) -> Cut:
        return Cut(*(int(v * factor) for v in vars(self).values()))


DEFAULT_CUT = Cut()
PROMPT_CUT = Cut(text_head=14000, text_tail=6000)  # last human prompts: 20,000
_CUTS = tuple(DEFAULT_CUT.scaled(s) for s in (1, 0.5, 0.25, 0.125))
_PROMPT_CUTS = (PROMPT_CUT, *_CUTS)


def _clip(text: str, head: int, tail: int = 0) -> str:
    """Keep ``head`` and ``tail`` characters around a ``[...N chars cut]`` marker."""
    cut = len(text) - head - tail
    if cut <= 0:
        return text
    return f"{text[:head]}[...{cut} chars cut]{text[len(text) - tail :]}"


def _covered_end(handle: Any, size: int) -> int:
    """Offset just after the last newline before ``size``; 0 when there is none."""
    pos = size
    while pos > 0:
        start = max(0, pos - READ_BLOCK)
        handle.seek(start)
        found = handle.read(pos - start).rfind(b"\n")
        if found >= 0:
            return start + found + 1
        pos = start
    return 0


def capture(log: Path | str) -> Capture:
    """Record the state of ``log`` and hash bytes ``[0, size)`` only."""
    path = os.path.abspath(log)
    try:
        with open(path, "rb") as handle:
            info = os.fstat(handle.fileno())
            size = info.st_size
            end = _covered_end(handle, size)
            handle.seek(0)
            whole = hashlib.sha256()
            covered = whole.copy() if end == 0 else None
            pos = 0
            while pos < size:
                block = handle.read(min(READ_BLOCK, size - pos))
                if not block:  # the file shrank while it was read
                    raise IntakeError(UNREADABLE_LOG)
                if covered is None and end <= pos + len(block):
                    whole.update(block[: end - pos])
                    covered = whole.copy()
                    whole.update(block[end - pos :])
                else:
                    whole.update(block)
                pos += len(block)
    except OSError as exc:
        raise IntakeError(UNREADABLE_LOG) from exc
    if end == 0:
        raise IntakeError(EMPTY_LOG)
    assert covered is not None
    return Capture(
        path=path,
        device=info.st_dev,
        inode=info.st_ino,
        mtime_ns=info.st_mtime_ns,
        captured_size=size,
        covered_end=end,
        pending_tail_bytes=size - end,
        captured_sha256=whole.hexdigest(),
        covered_sha256=covered.hexdigest(),
    )


def rehash_prefix(log: Path | str, covered_end: int) -> str:
    """sha256 hex of bytes ``[0, covered_end)`` of ``log``, and nothing else.

    For ``publish`` (design section 7.3 step 1). It reads only that prefix and
    returns only the hash: no byte of content is returned, written or sent. A file
    that is missing or unreadable raises ``OSError`` for the caller to map; a file
    shorter than ``covered_end`` gives the hash of what is there, which differs.
    """
    digest = hashlib.sha256()
    with open(log, "rb") as handle:
        left = covered_end
        while left > 0:
            block = handle.read(min(READ_BLOCK, left))
            if not block:
                break
            digest.update(block)
            left -= len(block)
    return digest.hexdigest()


def _covered_lines(cap: Capture) -> Iterator[tuple[int, str]]:
    """Yield ``(ln, line)`` of the covered prefix; check its hash at the end."""
    digest = hashlib.sha256()
    try:
        with open(cap.path, "rb") as handle:
            pos = ln = 0
            while pos < cap.covered_end:
                raw = handle.readline(cap.covered_end - pos)
                if not raw.endswith(b"\n"):
                    raise IntakeError(PREFIX_CHANGED)
                digest.update(raw)
                pos += len(raw)
                ln += 1
                yield ln, raw[:-1].decode("utf-8", "replace").removesuffix("\r")
    except OSError as exc:
        raise IntakeError(UNREADABLE_LOG) from exc
    if digest.hexdigest() != cap.covered_sha256:
        raise IntakeError(PREFIX_CHANGED)


def _parse(line: str) -> dict[str, Any] | None:
    """A JSON object with a string ``type``, else None."""
    try:
        record = json.loads(line)
    except (ValueError, RecursionError):
        return None
    if isinstance(record, dict) and isinstance(record.get("type"), str):
        return record
    return None


def sniff(first_lines: list[str], *, suffix: str = ".jsonl") -> str:
    """``jsonl`` when the suffix is ``.jsonl`` and at least 90% of the first
    ``min(20, n)`` non-empty lines parse as JSON objects with a ``type`` (F13)."""
    lines = [line for line in first_lines if line.strip()][:SNIFF_LINES]
    if suffix.lower() != ".jsonl" or not lines:
        return "text"
    parsed = sum(_parse(line) is not None for line in lines)
    return "jsonl" if parsed * 100 >= SNIFF_PERCENT * len(lines) else "text"


def is_human_prompt(record: dict[str, Any]) -> bool:
    """A ``user`` record that holds typed text, not only tool results."""
    if record.get("type") != "user" or record.get("isCompactSummary"):
        return False
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if isinstance(content, str):
        return bool(content.strip())
    if not isinstance(content, list):
        return False
    kinds = {b.get("type") for b in content if isinstance(b, dict)}
    return "text" in kinds and "tool_result" not in kinds


def _text_of(content: Any) -> str:
    """Plain text of a string or of a list of text blocks."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = (b.get("text") for b in content if isinstance(b, dict))
        return "\n".join(p for p in parts if isinstance(p, str))
    return ""


def _block(block: Any, cut: Cut) -> dict[str, Any] | None:
    if isinstance(block, str):
        return {"type": "text", "text": _clip(block, cut.text_head, cut.text_tail)}
    if not isinstance(block, dict):
        return None
    kind = str(block.get("type"))
    if kind in THINKING_BLOCKS:
        return None
    if kind == "text":
        text = _text_of([block])
        return {"type": kind, "text": _clip(text, cut.text_head, cut.text_tail)}
    if kind == "tool_use":
        given = block.get("input")
        given = given if isinstance(given, dict) else {}
        kept = {
            k: _clip(given[k], cut.field)
            for k in TOOL_INPUT_KEYS
            if isinstance(given.get(k), str)
        }
        return {"type": kind, "name": str(block.get("name"))[:80], "input": kept}
    if kind == "tool_result":
        text = _text_of(block.get("content"))
        return {
            "type": kind,
            "is_error": bool(block.get("is_error")),
            "content": _clip(text, cut.result_head, cut.result_tail),
        }
    return {"type": kind[:80]}


def _head(ln: int, record: dict[str, Any]) -> dict[str, Any]:
    out: dict[str, Any] = {"ln": ln, "type": record["type"]}
    if isinstance(record.get("timestamp"), str):
        out["ts"] = record["timestamp"]
    return out


def _message(ln: int, record: dict[str, Any], cut: Cut) -> dict[str, Any]:
    out = _head(ln, record)
    if record.get("isCompactSummary"):
        out["compact"] = True
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    blocks = [content] if isinstance(content, str) else content
    if isinstance(blocks, list):
        out["content"] = [b for b in (_block(x, cut) for x in blocks) if b]
    return out


def _system(ln: int, record: dict[str, Any], cut: Cut) -> dict[str, Any]:
    text = _text_of(record.get("content"))
    return {**_head(ln, record), "text": _clip(text, cut.text_head, cut.text_tail)}


def _queue(ln: int, record: dict[str, Any], cut: Cut) -> dict[str, Any]:
    out = {**_head(ln, record), "operation": str(record.get("operation"))[:40]}
    if record.get("operation") == "enqueue":  # the enqueued text only
        text = _text_of(record.get("content"))
        out["text"] = _clip(text, cut.text_head, cut.text_tail)
    return out


def _summary(ln: int, record: dict[str, Any], cut: Cut) -> dict[str, Any]:
    text = _text_of(record.get("summary"))
    return {**_head(ln, record), "text": _clip(text, cut.text_head, cut.text_tail)}


# Extension point E1: record type -> projector(ln, record, cut) -> output record.
# A type that is not listed here becomes a stub line.
PROJECTORS: dict[str, Callable[[int, dict[str, Any], Cut], dict[str, Any]]] = {
    "user": _message,
    "assistant": _message,
    "system": _system,
    "queue-operation": _queue,
    "summary": _summary,
}


def _project_text(ln: int, text: str, cut: Cut) -> dict[str, Any]:
    return {"ln": ln, "type": "text", "text": _clip(text, cut.text_head, cut.text_tail)}


def _dump(record: dict[str, Any]) -> str:
    return json.dumps(record, ensure_ascii=False, separators=(",", ":"))


def _render(
    build: Callable[[Cut], dict[str, Any]], cuts: tuple[Cut, ...], ln: int, cap: int
) -> str:
    """First cut whose line fits ``cap``; the line cap always wins."""
    for cut in cuts:
        line = _dump(build(cut))
        if len(line) <= cap:
            return line
    return _dump({"ln": ln, "x": "oversize"})


@dataclass
class Reduced:
    """Result of ``reduce``."""

    capture: Capture
    frozen_path: Path
    lines: list[str]
    format: str
    invalid_lines: int
    type_histogram: dict[str, int]
    redactions: dict[str, int]

    @property
    def frozen_lines(self) -> int:
        return len(self.lines)

    def records(self) -> Iterator[tuple[int, dict[str, Any]]]:
        """``(ln, full decoded record)`` for every covered line: no cut, no
        redaction. For facts only; never write or send these."""
        for ln, line in _covered_lines(self.capture):
            record = _parse(line) if self.format == "jsonl" else None
            yield ln, record if record is not None else {"type": "text", "text": line}


def reduce(cap: Capture, run_dir: Path, *, budget: Budget | None = None) -> Reduced:
    """Write ``frozen.jsonl`` in ``run_dir``: one reduced line per covered line."""
    limit = (budget or Budget()).line_cap
    first: list[str] = []
    for _, line in _covered_lines(cap):
        if line.strip():
            first.append(line)
        if len(first) == SNIFF_LINES:
            break
    if not first:
        raise IntakeError(EMPTY_LOG)
    jsonl = sniff(first, suffix=Path(cap.path).suffix) == "jsonl"

    out: list[str] = []
    histogram: Counter[str] = Counter()
    hits: Counter[str] = Counter()
    invalid = 0
    conversation = False
    prompts: deque[tuple[int, int, dict[str, Any]]] = deque(maxlen=LAST_PROMPTS)
    for ln, line in _covered_lines(cap):
        record = _parse(line) if jsonl else None
        if not line.strip():
            out.append(_dump({"ln": ln, "x": "blank"}))
        elif record is None:  # text mode, or a JSONL line that does not parse
            if jsonl:
                invalid += 1
            res = redact_text(line, source_label=LABEL)
            hits.update(res.hits)
            out.append(
                _render(lambda c: _project_text(ln, res.text, c), _CUTS, ln, limit)
            )
        elif record["type"] not in PROJECTORS:
            stub = redact_text(record["type"][:STUB_TYPE_CHARS], source_label=LABEL)
            hits.update(stub.hits)
            histogram[stub.text] += 1
            out.append(_dump({"ln": ln, "x": stub.text}))
        else:
            conversation |= record["type"] in ("user", "assistant")
            res = scan_json_line(line, source_label=LABEL, line_number=ln)
            hits.update(res.hits)
            clean = json.loads(res.text)
            project = PROJECTORS[clean["type"]]
            out.append(_render(lambda c: project(ln, clean, c), _CUTS, ln, limit))
            if is_human_prompt(clean):
                prompts.append((len(out) - 1, ln, clean))
    if jsonl and not conversation:
        raise IntakeError(NO_CONVERSATION)
    for index, ln, clean in prompts:  # the last 5 human prompts get the larger cut
        project = PROJECTORS[clean["type"]]
        out[index] = _render(lambda c: project(ln, clean, c), _PROMPT_CUTS, ln, limit)

    frozen_path = Path(run_dir) / FROZEN_FILE
    atomic_write(frozen_path, ("\n".join(out) + "\n").encode("utf-8", "replace"))
    return Reduced(
        capture=cap,
        frozen_path=frozen_path,
        lines=out,
        format="jsonl" if jsonl else "text",
        invalid_lines=invalid,
        type_histogram=dict(sorted(histogram.items())),
        redactions=dict(sorted(hits.items())),
    )
