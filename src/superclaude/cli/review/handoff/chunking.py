"""Chunk plan, pages and waves for /sc:handoff (design section 5.4 C6, section 6.2,
MR sections 2.3 stage 3, 4.1, 4.2 and 4.3).

``plan`` cuts the frozen lines greedily from line 1. When more than ``n_max``
chunks result, the older chunks are shortened (fidelity tiers F1, F2) and the lines
are cut again; what still does not fit becomes a skeleton over the oldest lines.
Frozen lines are already redacted by intake, so nothing here redacts; the only cut
is the fidelity-tier shortening of a line.

Read ``frozen.jsonl`` with ``load_lines`` (split on ``b"\\n"`` only): a line may hold
a raw U+2028, U+2029 or U+0085 that ``str.splitlines`` would split.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from dataclasses import dataclass
from math import ceil
from pathlib import Path
from typing import Any

from superclaude.cli.review.handoff.intake import Reduced, _clip, _dump, _text_of
from superclaude.cli.review.handoff.roles import WAVE_SIZE, Budget
from superclaude.cli.review.handoff.runstate import atomic_write

CHUNKS_SCHEMA = "handoff-chunks/1"
WAVES_SCHEMA = "handoff-waves/1"
CHUNKS_FILE = "chunks.json"
WAVES_FILE = "waves.json"
PAIR_SPAN = 5  # a tool_result at most this many lines after its tool_use
PROMPT_ZONE_PERCENT = 80  # a human prompt may end a chunk in its last 20%
SKELETON_PROMPT_CHARS = 300
# fidelity tier -> characters kept of (text, tool result, tool input)
TIER_LIMITS = {1: (1500, 200, 300), 2: (500, 80, 120)}


@dataclass(frozen=True)
class Chunk:
    """Frozen lines ``ln_start..ln_end`` (at the chunk's fidelity), one per line."""

    id: str
    ln_start: int
    ln_end: int
    fidelity: str  # "F0" (full), "F1" or "F2"
    lines: tuple[str, ...]

    @property
    def text(self) -> str:
        return "".join(line + "\n" for line in self.lines)

    @property
    def chars(self) -> int:
        return sum(len(line) + 1 for line in self.lines)

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.text.encode("utf-8", "replace")).hexdigest()


@dataclass(frozen=True)
class Skeleton:
    """Oldest lines kept as human prompts and file paths only; not a chunk."""

    ln_start: int
    ln_end: int
    lines: tuple[str, ...]

    @property
    def sha256(self) -> str:
        text = "\n".join(self.lines)
        return hashlib.sha256(text.encode("utf-8", "replace")).hexdigest()


@dataclass(frozen=True)
class Plan:
    """Skeleton (oldest lines, may be absent) followed by chunks, oldest first.

    The chunks tile ``[skeleton.ln_end + 1, frozen_lines]``, or ``[1, frozen_lines]``
    when there is no skeleton.
    """

    frozen_lines: int
    n_max: int
    greedy_count: int  # chunks of the first greedy cut, before any tier
    chunks: tuple[Chunk, ...]
    skeleton: Skeleton | None

    @property
    def plan_sha256(self) -> str:
        body = {
            "frozen_lines": self.frozen_lines,
            "n_max": self.n_max,
            "greedy_count": self.greedy_count,
            "chunks": [
                [c.id, c.ln_start, c.ln_end, c.chars, c.fidelity, c.sha256]
                for c in self.chunks
            ],
            "skeleton": self.skeleton
            and [self.skeleton.ln_start, self.skeleton.ln_end, self.skeleton.sha256],
        }
        raw = json.dumps(body, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Page:
    ln_start: int
    ln_end: int
    lines: tuple[str, ...]

    @property
    def chars(self) -> int:
        return sum(len(line) + 1 for line in self.lines)


def load_lines(path: Path | str) -> list[str]:
    """Lines of ``frozen.jsonl``, split on ``b"\\n"`` only."""
    parts = Path(path).read_bytes().split(b"\n")
    if parts and parts[-1] == b"":
        parts.pop()
    return [part.decode("utf-8", "replace") for part in parts]


def _load(line: str) -> dict[str, Any] | None:
    try:
        rec = json.loads(line)
    except (ValueError, RecursionError):
        return None
    return rec if isinstance(rec, dict) else None


def _kinds(rec: dict[str, Any]) -> set[str]:
    content = rec.get("content")
    if not isinstance(content, list):
        return set()
    return {str(b.get("type")) for b in content if isinstance(b, dict)}


def _is_human(rec: dict[str, Any]) -> bool:
    """A frozen ``user`` line that holds typed text, not only tool results."""
    kinds = _kinds(rec)
    return (
        rec.get("type") == "user"
        and not rec.get("compact")
        and "text" in kinds
        and "tool_result" not in kinds
    )


def _count(rec: dict[str, Any], kind: str) -> int:
    content = rec.get("content")
    if not isinstance(content, list):
        return 0
    return sum(1 for b in content if isinstance(b, dict) and b.get("type") == kind)


def _line_facts(line: str) -> tuple[int, int, bool]:
    """``(tool_use blocks, tool_result blocks, is human prompt)`` of a frozen line."""
    rec = _load(line)
    if rec is None:
        return 0, 0, False
    return _count(rec, "tool_use"), _count(rec, "tool_result"), _is_human(rec)


def _no_cut(facts: list[tuple[int, int, bool]]) -> list[bool]:
    """``out[k]`` is True when a cut after line ``k`` would split a tool pair.

    The log has no tool ids here, so a ``tool_result`` block closes the oldest
    ``tool_use`` block that is still open and at most 5 lines back (parallel calls
    and results arrive in order). Every line from the use up to the result is held.
    """
    out = [False] * len(facts)
    open_uses: list[int] = []  # line index of each open tool_use block, oldest first
    for j, (uses, results, _) in enumerate(facts):
        open_uses = [i for i in open_uses if j - i <= PAIR_SPAN]
        for _ in range(min(results, len(open_uses))):
            for k in range(open_uses.pop(0), j):
                out[k] = True
        open_uses += [j] * uses
    return out


def _pick(
    sizes: list[int],
    no_cut: list[bool],
    human: list[bool],
    limit: int,
    s: int,
    k: int,
) -> int:
    """End (exclusive) of the chunk starting at ``s`` whose next line ``k`` does not
    fit: the latest legal cut just before a human prompt in the last 20% of the
    budget, else the latest legal cut, else ``k`` (the hard budget wins)."""
    total = sum(sizes[s:k])
    fallback = None
    for p in range(k, s, -1):
        if total * 100 < limit * PROMPT_ZONE_PERCENT:
            break
        if not no_cut[p - 1]:
            if human[p]:
                return p
            fallback = fallback or p
        total -= sizes[p - 1]
    if fallback is not None:
        return fallback
    for p in range(k, s, -1):  # no cut in the prompt zone: any legal cut
        if not no_cut[p - 1]:
            return p
    return k


def _cut_run(
    sizes: list[int],
    no_cut: list[bool],
    human: list[bool],
    limit: int,
    a: int,
    b: int,
) -> list[tuple[int, int]]:
    """Greedy ``(start, end)`` pairs (0-based, end exclusive) over lines ``a..b``."""
    out = []
    s = a
    while s < b:
        k, total = s, 0
        while k < b and (k == s or total + sizes[k] <= limit):  # one line always fits
            total += sizes[k]
            k += 1
        if k < b:
            k = _pick(sizes, no_cut, human, limit, s, k)
        out.append((s, k))
        s = k
    return out


def _spans(
    view: list[str],
    fid: list[int],
    no_cut: list[bool],
    human: list[bool],
    limit: int,
) -> list[tuple[int, int]]:
    """Greedy cut of ``view``; a chunk never spans two fidelities."""
    sizes = [len(line) + 1 for line in view]
    out: list[tuple[int, int]] = []
    a = 0
    while a < len(view):
        b = a + 1
        while b < len(view) and fid[b] == fid[a]:
            b += 1
        out += _cut_run(sizes, no_cut, human, limit, a, b)
        a = b
    return out


def _shorten(line: str, tier: int) -> str:
    """The line at fidelity ``tier`` (1 or 2); never longer than the line itself."""
    text_cap, result_cap, input_cap = TIER_LIMITS[tier]
    rec = _load(line)
    if rec is None:
        return line

    def cut(value: str, cap: int) -> str:
        head = cap * 2 // 3
        return _clip(value, head, cap - head)

    if isinstance(rec.get("text"), str):
        rec["text"] = cut(rec["text"], text_cap)
    content = rec.get("content")
    for block in content if isinstance(content, list) else ():
        if not isinstance(block, dict):
            continue
        if block.get("type") == "text" and isinstance(block.get("text"), str):
            block["text"] = cut(block["text"], text_cap)
        elif block.get("type") == "tool_result" and isinstance(
            block.get("content"), str
        ):
            block["content"] = cut(block["content"], result_cap)
        elif block.get("type") == "tool_use" and isinstance(block.get("input"), dict):
            given = block["input"]
            for key, value in given.items():
                if isinstance(value, str):
                    given[key] = _clip(value, input_cap)
    out = _dump(rec)
    return out if len(out) < len(line) else line


def _skeleton_lines(lines: Sequence[str]) -> tuple[str, ...]:
    """Human prompts and file paths of the oldest lines, nothing else."""
    out = []
    for ln, line in enumerate(lines, 1):
        rec = _load(line)
        if rec is None:
            continue
        if _is_human(rec):
            text = " ".join(_text_of(rec.get("content")).split())
            out.append(f"L{ln} prompt: {_clip(text, SKELETON_PROMPT_CHARS)}")
        for block in rec.get("content") if isinstance(rec.get("content"), list) else ():
            given = block.get("input") if isinstance(block, dict) else None
            if isinstance(given, dict) and isinstance(given.get("file_path"), str):
                out.append(f"L{ln} path: {given['file_path']}")
    return tuple(out)


def plan(reduced: Reduced | Sequence[str], budget: Budget | None = None) -> Plan:
    """Chunk plan of the frozen lines (``Reduced`` or a list of lines)."""
    budget = budget or Budget()
    lines = list(getattr(reduced, "lines", reduced))
    n_max = budget.n_max()
    facts = [_line_facts(line) for line in lines]
    no_cut = _no_cut(facts)
    human = [f[2] for f in facts]
    fid = [0] * len(lines)
    view = list(lines)

    def cut() -> list[tuple[int, int]]:
        return _spans(view, fid, no_cut, human, budget.chunk_chars)

    spans = cut()
    greedy_count = len(spans)
    first_f1, first_f2 = ceil(n_max / 3), ceil(2 * n_max / 3)  # ranks from the newest
    while n_max and len(spans) > n_max:
        changed = False
        for rank, (a, b) in enumerate(reversed(spans)):
            tier = 2 if rank >= first_f2 else 1 if rank >= first_f1 else 0
            if tier > fid[a]:  # a tier only ever goes up, so this ends
                for i in range(a, b):
                    fid[i], view[i] = tier, _shorten(lines[i], tier)
                changed = True
        if not changed:
            break
        spans = cut()

    kept = spans[max(0, len(spans) - n_max) :]
    skeleton_end = kept[0][0] if kept else len(lines)
    skeleton = None
    if skeleton_end:
        skeleton = Skeleton(1, skeleton_end, _skeleton_lines(lines[:skeleton_end]))
    chunks = tuple(
        Chunk(f"c{n:02d}", a + 1, b, f"F{fid[a]}", tuple(view[a:b]))
        for n, (a, b) in enumerate(kept, 1)
    )
    return Plan(len(lines), n_max, greedy_count, chunks, skeleton)


def pages(chunk: Chunk, budget: Budget | None = None) -> list[Page]:
    """Split a chunk into pages of at most ``page_chars`` on line boundaries."""
    limit = (budget or Budget()).page_chars
    out: list[Page] = []
    current: list[str] = []
    size, start = 0, chunk.ln_start
    for line in chunk.lines:
        if current and size + len(line) + 1 > limit:
            out.append(Page(start, start + len(current) - 1, tuple(current)))
            start += len(current)
            current, size = [], 0
        current.append(line)
        size += len(line) + 1
    if current:
        out.append(Page(start, start + len(current) - 1, tuple(current)))
    return out


def waves(plan_: Plan) -> list[list[str]]:
    """Chunk ids newest first, at most 3 per wave."""
    ids = [c.id for c in reversed(plan_.chunks)]
    return [ids[i : i + WAVE_SIZE] for i in range(0, len(ids), WAVE_SIZE)]


def content_key(
    chunk: Chunk, brief_sha: str, requested_model: str, policy_sha: str
) -> str:
    """Cache key of a chunk summary: the chunk text, brief, model and policy."""
    raw = "\n".join((chunk.sha256, brief_sha, requested_model, policy_sha))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def write_chunks(
    plan_: Plan, run_dir: Path | str, budget: Budget | None = None
) -> Path:
    """Write ``chunks.json`` (schema ``handoff-chunks/1``) in ``run_dir``."""
    budget = budget or Budget()
    skeleton = plan_.skeleton
    body = {
        "schema": CHUNKS_SCHEMA,
        "plan_sha256": plan_.plan_sha256,
        "n_max": plan_.n_max,
        "greedy_count": plan_.greedy_count,
        "chunks": [
            {
                "id": c.id,
                "ln_start": c.ln_start,
                "ln_end": c.ln_end,
                "chars": c.chars,
                "fidelity": c.fidelity,
                "sha256": c.sha256,
                "pages": [
                    {"ln_start": p.ln_start, "ln_end": p.ln_end, "chars": p.chars}
                    for p in pages(c, budget)
                ],
            }
            for c in plan_.chunks
        ],
        "skeleton": skeleton
        and {"ln_start": skeleton.ln_start, "ln_end": skeleton.ln_end},
    }
    path = Path(run_dir) / CHUNKS_FILE
    atomic_write(path, json.dumps(body, indent=2, ensure_ascii=False) + "\n")
    return path


def write_waves(plan_: Plan, run_dir: Path | str) -> Path:
    """Write ``waves.json`` (schema ``handoff-waves/1``) in ``run_dir``."""
    body = {
        "schema": WAVES_SCHEMA,
        "plan_sha256": plan_.plan_sha256,
        "waves": waves(plan_),
    }
    path = Path(run_dir) / WAVES_FILE
    atomic_write(path, json.dumps(body, indent=2, ensure_ascii=False) + "\n")
    return path
