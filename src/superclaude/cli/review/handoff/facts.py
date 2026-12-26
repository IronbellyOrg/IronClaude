"""Deterministic facts for /sc:handoff (design section 5.4 C5, section 6.2, MR
sections 2.3 stage 2 and 5.4).

``extract`` reads the full decoded records that ``Reduced.records`` yields (before
any cut) in one pass and writes ``facts.json`` beside ``frozen.jsonl``. It makes no
model call and no network call. Every string that reaches the file passes
``safety.redact_text``; the hit counts by pattern name are on ``Facts.redactions``
(the design's ``facts.json`` table has no key for them), never in the file.

The extractors keep raw, uncut text. A string is shortened in one place only,
``_fit``, which redacts the whole string first and cuts second, so a cut can never
split a secret. ``_newest`` shortens a list of facts, never a string. A test
checks that no other slice exists in this module.
"""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from superclaude.cli.review.handoff.intake import Reduced, _text_of, is_human_prompt
from superclaude.cli.review.handoff.runstate import atomic_write
from superclaude.cli.review.handoff.safety import redact_text

SCHEMA = "handoff-facts/1"
FACTS_FILE = "facts.json"
LABEL = "facts"
PROMPT_CAP = 2000
LAST_PROMPT_CAP = 8000
LAST_PROMPTS = 5
COMMAND_CAP = 800
LINE_CAP = 300
CRITICAL_CAP = 500
TOOL_NAME_CAP = 80
MAX_LISTED = 10  # newest standing instructions and uncertain outward actions kept
RESULT_TAIL = 2000  # a test summary sits at the end of the output
EDIT_TOOLS = ("Edit", "Write", "NotebookEdit")
NO_PROMPT_TEXT = "the log holds no human prompt"
WAITING = "unanswered tool call or permission prompt"

TEST_COMMAND = re.compile(r"pytest|make test|ruff|npm test|cargo test")
RESULT_FAILED = re.compile(
    r"\b[1-9]\d* (?:failed|errors?)\b|\bFAILED\b|Found \d+ errors?|test result: FAILED"
)
RESULT_PASSED = re.compile(r"\b\d+ passed\b|All checks passed|test result: ok")
URL = re.compile(r"https://github\.com/[\w.\-]+/[\w.\-]+/(?:pull|issues)/\d+")
STANDING = re.compile(
    r"^\W*(?:standing instruction|important|rule|always|never|do not|must)\b"
    r"|\bfrom now on\b",
    re.IGNORECASE,
)
# blocks the harness adds inside a person's own message
INJECTED = re.compile(
    r"<(system-reminder|ide_opened_file|ide_selection|session-context)\b[^>]*>"
    r".*?(?:</\1[^>]*>|\Z)",
    re.DOTALL,
)
# text the person pasted: part of their message, but not words they typed
PASTED = re.compile(r"<(pasted_content)\b[^>]*>.*?(?:</\1[^>]*>|\Z)", re.DOTALL)
# written by another session, agent, command or the harness: a known tag anywhere, or
# a whole hyphenated or underscored element that opens the message
OTHER_SENDER = re.compile(
    r"<(?:cross-session-message|teammate-message|agent-message|task-notification"
    r"|local-command-(?:stdout|stderr|caveat)|bash-(?:input|stdout|stderr))\b"
    r"|\A<(?!command-)([a-z]+[-_][\w-]*)\b.*</\1\s*>"
    r"|\A\[Request interrupted",
    re.DOTALL,
)
COMMAND_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.DOTALL)
OUTWARD = re.compile(
    r"\bgit push\b|\bgh (?:pr|issue|release) (?:create|merge|comment|close|edit)\b"
    r"|\bgh api\b|\bgit reset --hard\b|\brm -rf?\b|\bnpm publish\b|\bdocker push\b"
    r"|\bcurl\b.*-X\s*(?:POST|PUT|PATCH|DELETE)",
)
NEXT_ACTION = re.compile(r"^\W*next(?: steps?)?\b\s*[:\-]", re.IGNORECASE)


@dataclass
class _Command:
    raw: str
    ln: int
    test_command: bool
    outward: bool
    is_error: bool | None = None
    test: bool = False
    outcome: str = "none"


@dataclass
class Acc:
    """What the extractors collect in one pass over the records (raw, uncut)."""

    hits: Counter[str] = field(default_factory=Counter)
    memo: dict[str, str] = field(default_factory=dict)
    prompts: list[tuple[int, str | None, str]] = field(default_factory=list)
    branches: dict[str, list[int]] = field(default_factory=dict)
    cwds: dict[str, list[int]] = field(default_factory=dict)
    files: dict[str, int] = field(default_factory=dict)
    commands: list[_Command] = field(default_factory=list)
    open_commands: dict[str, _Command] = field(default_factory=dict)
    urls: set[str] = field(default_factory=set)
    first_ts: str | None = None
    last_ts: str | None = None
    tools: Counter[str] = field(default_factory=Counter)
    pending: tuple[int, str] | None = None
    open_tools: dict[str, tuple[int, str, str]] = field(default_factory=dict)
    standing: dict[str, int] = field(default_factory=dict)
    asked: set[str] = field(default_factory=set)  # ids of AskUserQuestion calls
    status: tuple[int, str] | None = None
    next_action: tuple[int, str] | None = None
    last_is_prompt: bool = False

    def clean(self, text: str) -> str:
        """Redact ``text`` once per distinct string; count its hits once."""
        if text not in self.memo:
            result = redact_text(text, source_label=LABEL)
            self.hits.update(result.hits)
            self.memo[text] = result.text
        return self.memo[text]


Extractor = Callable[[Acc, int, dict[str, Any]], None]


def _fit(acc: Acc, text: str, cap: int, *, tail: bool = False) -> str:
    """Redact all of ``text``, then keep its first (or last) ``cap`` characters.

    The only function that shortens a string: redaction runs on the whole text
    before the cut, so the cut can never fall inside a secret.
    """
    return acc.clean(text)[-cap:] if tail else acc.clean(text)[:cap]


def _newest(items: Iterable[Any], n: int) -> list[Any]:
    """The last ``n`` items of a list of facts (never used on a string)."""
    return list(items)[-n:]


def _blocks(record: dict[str, Any]) -> list[dict[str, Any]]:
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, list):
        return []
    return [b for b in content if isinstance(b, dict)]


def _tool_uses(record: dict[str, Any]) -> Iterator[tuple[str, dict[str, Any], Any]]:
    """``(name, input, id)`` of every tool call of an assistant record."""
    if record.get("type") != "assistant":
        return
    for block in _blocks(record):
        if block.get("type") == "tool_use":
            given = block.get("input")
            yield (
                str(block.get("name")),
                given if isinstance(given, dict) else {},
                block.get("id"),
            )


def _tool_results(record: dict[str, Any]) -> Iterator[tuple[Any, bool, str]]:
    """``(tool_use_id, is_error, text)`` of every tool result of a user record."""
    if record.get("type") != "user":
        return
    for block in _blocks(record):
        if block.get("type") == "tool_result":
            yield (
                block.get("tool_use_id"),
                bool(block.get("is_error")),
                _text_of(block.get("content")),
            )


def _assistant_texts(record: dict[str, Any]) -> list[str]:
    if record.get("type") != "assistant":
        return []
    return [
        b["text"]
        for b in _blocks(record)
        if b.get("type") == "text" and isinstance(b.get("text"), str)
    ]


def _prompt_text(record: dict[str, Any]) -> str:
    return _text_of(record["message"]["content"])


def _span(seen: dict[str, list[int]], key: Any, ln: int) -> None:
    if isinstance(key, str) and key:
        seen.setdefault(key, [ln, ln])[1] = ln


# ---- extractors: each reads one full record and updates ``acc`` -------------


def _sent(record: dict[str, Any]) -> str:
    """The message the person sent, or "" when it is not theirs or that cannot be told.

    A message another program types into the terminal with no mark in the log
    looks like the person's and is not told apart.
    """
    if not is_human_prompt(record) or record.get("isMeta") or record.get("isSidechain"):
        return ""
    origin = record.get("origin")
    if isinstance(origin, dict) and origin.get("kind") != "human":
        return ""
    text = INJECTED.sub("\n", _prompt_text(record)).strip()
    return "" if OTHER_SENDER.search(PASTED.sub("", text).strip()) else text


def x_prompts(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    if text := _sent(record):
        ts = record.get("timestamp")
        acc.prompts.append((ln, ts if isinstance(ts, str) else None, text))


def x_branches(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    _span(acc.branches, record.get("gitBranch"), ln)


def x_cwds(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    _span(acc.cwds, record.get("cwd"), ln)


def x_files(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    for name, given, _ in _tool_uses(record):
        path = given.get("file_path") or given.get("notebook_path")
        if name in EDIT_TOOLS and isinstance(path, str):
            acc.files[path] = ln


def x_commands(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    for name, given, use_id in _tool_uses(record):
        command = given.get("command")
        if name == "Bash" and isinstance(command, str):
            entry = _Command(
                raw=command,
                ln=ln,
                test_command=bool(TEST_COMMAND.search(command)),
                outward=bool(OUTWARD.search(command)),
            )
            acc.commands.append(entry)
            if isinstance(use_id, str):
                acc.open_commands[use_id] = entry
    for use_id, is_error, text in _tool_results(record):
        entry = acc.open_commands.pop(use_id, None) if isinstance(use_id, str) else None
        if entry is None:
            continue
        entry.is_error = is_error
        entry.outcome = "error" if is_error else "ok"
        start = max(0, len(text) - RESULT_TAIL)  # a start position, not a slice
        failed = RESULT_FAILED.search(text, start)
        if entry.test_command and (failed or RESULT_PASSED.search(text, start)):
            entry.test = True
            entry.outcome = "failed" if failed else "passed"


def x_urls(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    acc.urls.update(URL.findall(json.dumps(record, ensure_ascii=False)))


def x_timestamps(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    ts = record.get("timestamp")
    if isinstance(ts, str) and ts:
        acc.first_ts = acc.first_ts or ts
        acc.last_ts = ts


def x_tools(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    for name, _, _ in _tool_uses(record):
        acc.tools[name] += 1


def _question(record: dict[str, Any]) -> str | None:
    """The last question the assistant asks in ``record``, if any."""
    found = None
    for block in _blocks(record) if record.get("type") == "assistant" else []:
        if block.get("type") == "text" and isinstance(block.get("text"), str):
            lines = block["text"].strip().splitlines()
            if lines and lines[-1].rstrip().endswith("?"):
                found = lines[-1].strip()
        elif block.get("type") == "tool_use" and block.get("name") == "AskUserQuestion":
            given = block.get("input") if isinstance(block.get("input"), dict) else {}
            asked = given.get("questions")
            if isinstance(asked, list) and asked and isinstance(asked[0], dict):
                given = asked[0]
            if isinstance(given.get("question"), str):
                found = given["question"]
    return found


def x_pending(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    """A question stays unanswered until the person's next message or answer.

    A tool call with no result by the end of the log is a permission prompt
    that was never answered; ``extract`` turns the newest one into the pending item.
    """
    if _sent(record):
        acc.pending = None
        acc.open_tools.clear()
        return
    if _answers(acc, record):
        acc.pending = None
    for name, given, use_id in _tool_uses(record):
        if isinstance(use_id, str):
            keys = ("file_path", "notebook_path", "command", "pattern", "description")
            detail = next((str(given[k]) for k in keys if given.get(k)), "")
            acc.open_tools[use_id] = (ln, name, detail)
    for use_id, _, _ in _tool_results(record):
        if isinstance(use_id, str):
            acc.open_tools.pop(use_id, None)
    if not record.get("isSidechain") and (asked := _question(record)) is not None:
        acc.pending = (ln, asked)


def _typed(record: dict[str, Any]) -> str:
    """The words the person typed: their message without pasted text, and for a
    slash command its arguments."""
    text = PASTED.sub("\n", _sent(record))
    if "<command-name>" in text:
        text = "\n".join(COMMAND_ARGS.findall(text))
    return text


def _answers(acc: Acc, record: dict[str, Any]) -> list[str]:
    """The person's answers to an ``AskUserQuestion`` call, never its questions."""
    results = list(_tool_results(record))
    if record.get("isSidechain") or len(results) != 1:
        return []
    use_id, is_error, _ = results[0]
    given = record.get("toolUseResult")
    answers = given.get("answers") if isinstance(given, dict) else None
    if is_error or use_id not in acc.asked or not isinstance(answers, dict):
        return []
    return [a for a in answers.values() if isinstance(a, str)]


def x_standing(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    """Instruction-like lines of the person's own words (full text): typed messages
    and answers to questions. Never tool output or another sender's message."""
    for name, _, use_id in _tool_uses(record):
        if name == "AskUserQuestion" and isinstance(use_id, str):
            acc.asked.add(use_id)
    for text in [_typed(record), *_answers(acc, record)]:
        for line in text.splitlines():
            if STANDING.search(line):
                raw = line.strip()
                acc.standing.pop(raw, None)  # a repeat moves to the newest place
                acc.standing[raw] = ln


def x_status(acc: Acc, ln: int, record: dict[str, Any]) -> None:
    """Latest assistant text, a ``Next:`` line, and whether a prompt came last."""
    if _sent(record):
        acc.next_action = None
        acc.last_is_prompt = True
    elif record.get("type") == "assistant" and not record.get("isSidechain"):
        acc.last_is_prompt = False
        for text in _assistant_texts(record):
            acc.status = (ln, text)
            for line in text.splitlines():
                if NEXT_ACTION.search(line):
                    acc.next_action = (ln, line.strip())


# Extension point E2: add a function here to collect one more kind of fact.
EXTRACTORS: tuple[Extractor, ...] = (
    x_prompts,
    x_branches,
    x_cwds,
    x_files,
    x_commands,
    x_urls,
    x_timestamps,
    x_tools,
    x_pending,
    x_standing,
    x_status,
)


@dataclass
class Facts:
    """The content of ``facts.json`` (with its ``sha256``) and the hit counts."""

    data: dict[str, Any]
    path: Path
    redactions: dict[str, int]

    @property
    def sha256(self) -> str:
        return self.data["sha256"]


def facts_sha256(content: dict[str, Any]) -> str:
    """Hash of the content without its ``sha256`` key: sorted keys, compact."""
    body = {k: v for k, v in content.items() if k != "sha256"}
    raw = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _spans(seen: dict[str, list[int]], first: str, last: str) -> list[dict[str, Any]]:
    ordered = sorted(seen.items(), key=lambda kv: (kv[1][0], kv[0]))
    return [{"name": k, first: v[0], last: v[1]} for k, v in ordered]


def _pending(acc: Acc) -> dict[str, Any] | None:
    """The pending question, or the newest unanswered tool call if it is later."""
    pending = acc.pending
    if acc.open_tools:
        use_ln, name, detail = list(acc.open_tools.values())[-1]
        if pending is None or use_ln > pending[0]:
            waiting = f"{WAITING}: {name} {_fit(acc, detail, LINE_CAP)}"
            pending = (use_ln, waiting.strip())
    if pending is None:
        return None
    return {"ln": pending[0], "text": _fit(acc, pending[1], CRITICAL_CAP)}


def _critical(acc: Acc, pending: dict[str, Any] | None) -> list[dict[str, Any]]:
    """Fixed order of kinds, so the list is stable."""

    def item(kind: str, ln: int, text: str) -> dict[str, Any]:
        return {"kind": kind, "ln": ln, "text": text}

    out = [
        item("standing_instruction", n, _fit(acc, line, LINE_CAP))
        for line, n in _newest(acc.standing.items(), MAX_LISTED)
    ]
    if pending:
        out.append(item("pending_question", pending["ln"], pending["text"]))
    uncertain = [c for c in acc.commands if c.outward and c.is_error is not False]
    for c in _newest(uncertain, MAX_LISTED):
        why = "no result" if c.is_error is None else "error"
        out.append(
            item(
                "uncertain_outward_action",
                c.ln,
                f"{_fit(acc, c.raw, LINE_CAP)} ({why})",
            )
        )
    if acc.prompts:
        last_ln, _, last_text = acc.prompts[-1]
        out.append(item("latest_goal", last_ln, _fit(acc, last_text, CRITICAL_CAP)))
    else:
        out.append(item("no_human_prompt", 0, NO_PROMPT_TEXT))
    if acc.status:
        ln, text = acc.status
        out.append(
            item("latest_status", ln, _fit(acc, text.strip(), CRITICAL_CAP, tail=True))
        )
    if acc.prompts and acc.last_is_prompt:
        out.append(
            item("next_requested_action", last_ln, _fit(acc, last_text, CRITICAL_CAP))
        )
    elif acc.next_action:
        ln, line = acc.next_action
        out.append(item("next_requested_action", ln, _fit(acc, line, CRITICAL_CAP)))
    return out


def _scrub(obj: Any, acc: Acc) -> Any:
    """Every string, key or value, passes ``redact_text`` before it is written."""
    if isinstance(obj, str):
        return acc.clean(obj)
    if isinstance(obj, list):
        return [_scrub(item, acc) for item in obj]
    if isinstance(obj, dict):
        return {_scrub(k, acc): _scrub(v, acc) for k, v in obj.items()}
    return obj


def _tool_histogram(acc: Acc) -> dict[str, int]:
    merged: Counter[str] = Counter()
    for name, count in acc.tools.items():
        merged[_fit(acc, name, TOOL_NAME_CAP)] += count
    return dict(sorted(merged.items()))


def extract(
    reduced: Reduced, full_records: Iterable[tuple[int, dict[str, Any]]]
) -> Facts:
    """Collect the facts of one log and write ``facts.json`` next to ``frozen.jsonl``."""
    acc = Acc()
    for ln, record in full_records:
        for extractor in EXTRACTORS:
            extractor(acc, ln, record)

    last_from = max(0, len(acc.prompts) - LAST_PROMPTS)
    prompts = [
        {
            "ln": ln,
            "ts": ts,
            "text": _fit(acc, raw, LAST_PROMPT_CAP if i >= last_from else PROMPT_CAP),
        }
        for i, (ln, ts, raw) in enumerate(acc.prompts)
    ]
    pending = _pending(acc)
    content: dict[str, Any] = {
        "schema": SCHEMA,
        "human_prompts": prompts,
        "branches": _spans(acc.branches, "first_ln", "last_ln"),
        "cwds": _spans(acc.cwds, "first_ln", "last_ln"),
        "files_edited": [
            {"path": p, "last_ln": n} for p, n in sorted(acc.files.items())
        ],
        "commands": [
            {
                "cmd": _fit(acc, c.raw, COMMAND_CAP),
                "ln": c.ln,
                "is_error": c.is_error,
                "test": c.test,
                "outcome": c.outcome,
            }
            for c in acc.commands
        ],
        "urls": sorted(acc.urls),
        "first_ts": acc.first_ts,
        "last_ts": acc.last_ts,
        "tool_histogram": _tool_histogram(acc),
        "unknown_type_histogram": dict(sorted(reduced.type_histogram.items())),
        "pending_question": pending,
        "critical": _critical(acc, pending),
    }
    content = _scrub(content, acc)
    digest = facts_sha256(content)
    body = json.loads(json.dumps(content, sort_keys=True))  # nested keys sorted
    document = {"schema": body.pop("schema"), **body, "sha256": digest}
    path = Path(reduced.frozen_path).parent / FACTS_FILE
    atomic_write(path, json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    return Facts(data=document, path=path, redactions=dict(sorted(acc.hits.items())))


def critical_facts(facts: Facts) -> list[dict[str, Any]]:
    """The ``critical`` list: ``{kind, ln, text}`` items."""
    return list(facts.data["critical"])
