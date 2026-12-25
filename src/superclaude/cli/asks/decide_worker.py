"""Prove, read only, that the session behind an ask is a worker of this coordinator (issue 1685).

``asks decide`` sends an answer without a person only to a proven worker. Every step is required,
and any error or missing piece means unproven, which sends the question to a person:

* the session's own saved conversation holds a dispatch preamble, which names the Dispatch;
* that Dispatch is in the worker list of the Run bound to this terminal;
* the worker's checkout is the one the ledger row names, and not the Coordinator checkout;
* a ccsession tab record ties the session to the terminal Orca gave that worker.

The Dispatch id stored on the ledger row is never used. The only Orca calls are ``orchestration
run-current`` and ``orchestration worker-list``.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from dataclasses import dataclass
from datetime import timedelta
from pathlib import Path

from superclaude.cli.coord_standing import evidence, owned
from superclaude.cli.coord_standing.store import StandingStateError
from superclaude.cli.engine.clock import parse_time
from superclaude.cli.sweep import probes
from superclaude.cli.sweep.asks import unwrap_paste

from . import relay
from .decision_match import ANYWHERE_MARKERS, MACHINE_PREFIXES, NOTICE_HEADER

# The owner's ruling (issue 1685): no automatic answer when the person typed in the worker's session
# after the question or in this long before it.
PERSON_WINDOW = timedelta(seconds=900)
COORDINATOR_DIR = "Coordinator"
_SESSION = re.compile(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")
_PREAMBLE_MARK = "Your task ID is:"
_DISPATCH = re.compile(r"--dispatch-id (ctx_[0-9a-f]+)")
_INTERRUPT = "[Request interrupted"
_PEER = "Another Claude session sent a message"
# Automated text. A typed slash command and an interrupt are a person's, so their prefixes are out.
_AUTOMATED = tuple(p for p in MACHINE_PREFIXES if p not in ("<command-", _INTERRUPT))
# The lines around Claude Code's input box: the top rule may carry the session name.
_TOP_RULE = re.compile(r"─{10,}(?: \S.* ─+)?")
_RULE = re.compile(r"─{10,}")
_FOOTER = re.compile(r"\s*(?:⏵⏵|⏸|\? for shortcuts)")
# A turn that is running, or a prompt that waits for a choice.
_BUSY = re.compile(r"esc to (?:interrupt|cancel)|^\s*[·✢✳✶✻✽*]\s+\S.*…", re.IGNORECASE)


@dataclass(frozen=True)
class Proof:
    """What is proven about one ask. ``dispatch`` is None when nothing is; ``why`` says why."""

    dispatch: str | None = None
    terminal: str | None = None
    released: bool = False
    person_typed: bool = False
    transcript: Path | None = None
    why: str = ""


def session_of(ask_id: object) -> str | None:
    """The session id of ``ask1:<session>:...``, None when the ask id holds none."""
    parts = str(ask_id).split(":")
    return parts[1] if len(parts) > 2 and _SESSION.fullmatch(parts[1]) else None


def read_records(transcript: Path) -> list[dict]:
    """Every line of a saved conversation. ValueError on a line that is not a JSON object: a line
    that cannot be read may be the person's."""
    with open(transcript, encoding="utf-8", errors="replace") as handle:
        try:
            records = [json.loads(line) for line in handle if line.strip()]
        except RecursionError as exc:  # a deeply nested line
            raise ValueError("a line nested too deep") from exc
    if not all(isinstance(r, dict) for r in records):
        raise ValueError("a line that is not a JSON object")
    return records


def _blocks(content: object) -> list[dict]:
    if isinstance(content, str):
        return [{"type": "text", "text": content}]
    return (
        [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
    )


def _content(record: dict) -> list[dict]:
    """The content blocks of a ``user`` record or a ``queued_command`` attachment, else none."""
    if record.get("type") == "user":
        message = record.get("message")
        return _blocks(message.get("content") if isinstance(message, dict) else None)
    attachment = record.get("attachment")
    if record.get("type") == "attachment" and isinstance(attachment, dict):
        if attachment.get("type") == "queued_command":
            return _blocks(attachment.get("prompt"))
    return []


def _text(blocks: list[dict]) -> str:
    return "\n".join(
        b["text"]
        for b in blocks
        if b.get("type") == "text" and isinstance(b.get("text"), str)
    )


def prompt_text(record: dict) -> str:
    """The text put to the session by ``record``: empty for a tool result, a meta record, a
    compaction summary or a side chain."""
    # A queued message carries ``isMeta`` inside its attachment, a user record at the top.
    attachment = record.get("attachment")
    holders = (record, attachment if isinstance(attachment, dict) else {})
    if any(
        h.get(k) for h in holders for k in ("isMeta", "isCompactSummary", "isSidechain")
    ):
        return ""
    blocks = _content(record)
    if any(b.get("type") == "tool_result" for b in blocks):
        return ""
    return _text(blocks).strip()


def _is_preamble(text: str) -> bool:
    return _PREAMBLE_MARK in text and _DISPATCH.search(text) is not None


def _persons(text: str) -> bool:
    """True when prompt ``text`` is the person's: anything not known to be automated."""
    return not (
        not text
        or _is_preamble(text)
        or text.startswith(_AUTOMATED)
        or text.startswith(_PEER)
        or NOTICE_HEADER.match(text)
        or any(marker in text for marker in ANYWHERE_MARKERS)
        or unwrap_paste(text).startswith("[coordinator")
    )


def person_typed(records: list[dict], asked_at: object) -> bool:
    """True when a person acted in the session since ``PERSON_WINDOW`` before ``asked_at``.

    A prompt of the person, an interrupt and an answer picked in ``AskUserQuestion`` count. A
    record with no time counts, and so does a question with no time.
    """
    asked = parse_time(asked_at)
    if asked is None:
        return True
    since = asked - PERSON_WINDOW
    pickers: set[object] = set()
    for record in records:
        message = record.get("message")
        blocks = _blocks(message.get("content") if isinstance(message, dict) else None)
        if record.get("type") == "assistant":
            pickers |= {
                b.get("id")
                for b in blocks
                if b.get("type") == "tool_use" and b.get("name") == "AskUserQuestion"
            }
        acted = (
            _persons(prompt_text(record))
            or any(
                text.startswith(_INTERRUPT)
                for text in (str(b.get("text")) for b in _content(record))
            )
            or any(
                b.get("type") == "tool_result" and b.get("tool_use_id") in pickers
                for b in blocks
            )
        )
        if acted:
            at = parse_time(record.get("timestamp"))
            if at is None or at >= since:
                return True
    return False


def _dispatch_of(records: list[dict]) -> str | None:
    """The Dispatch id of the latest preamble put to the session."""
    for record in reversed(records):
        text = prompt_text(record)
        if _is_preamble(text):
            return _DISPATCH.search(text)[1]
    return None


def session_moved(transcript: Path) -> bool:
    """True when another conversation of the same folder was written to after ``transcript``."""
    newest = max(transcript.parent.glob("*.jsonl"), key=lambda p: p.stat().st_mtime_ns)
    return newest != transcript


def moved_on(records: list[dict], ask_id: str) -> bool:
    """True when the conversation went on after the record that asked (the ``rec:<uuid>`` of the
    ask id), or that record cannot be found."""
    asked = re.search(r":rec:([^#]+)#", ask_id)
    for index, record in enumerate(records):
        if asked and record.get("uuid") == asked[1]:
            return any(
                r.get("type") == "assistant" or prompt_text(r)
                for r in records[index + 1 :]
            )
    return True


def typed_record(records: list[dict], line: str, since: object) -> str | None:
    """The id of the prompt, at or after ``since``, whose text is the typed ``line``."""
    start, want = parse_time(since), " ".join(line.split())
    for record in records:
        at = parse_time(record.get("timestamp"))
        if start is None or at is None or at < start:
            continue
        if " ".join(unwrap_paste(prompt_text(record)).split()) == want:
            return record.get("uuid")
    return None


def idle_prompt(terminal: dict) -> bool:
    """True only when a screen read positively shows Claude Code waiting with an empty prompt.

    Orca reports typed but unsent text in ``draft``, not on the screen lines. The input box is the
    two rules around a bare ``❯`` with the mode line as the last line: a shell may use ``❯`` too, and
    a box left over above a shell prompt is not the last thing on the screen. Anything else is False.
    """
    tail = terminal.get("tail")
    if isinstance(tail, str):
        tail = tail.splitlines()
    if terminal.get("draft") or not isinstance(tail, list):
        return False
    lines = [str(line).rstrip() for line in tail]
    while lines and not lines[-1]:
        lines.pop()
    if len(lines) < 4 or any(_BUSY.search(line) for line in lines):
        return False
    top, prompt, bottom, footer = lines[-4:]
    return bool(
        _TOP_RULE.fullmatch(top)
        and prompt == "❯"
        and _RULE.fullmatch(bottom)
        and _FOOTER.match(footer)
    )


def default_run() -> str:
    return probes.bind_run(probes.Budget())


def prove(
    row: dict,
    *,
    resolve_run: Callable[[], str] | None = None,
    runner: Callable | None = None,
    projects: Path | None = None,
    tab_dir: Path | None = None,
) -> Proof:
    """The proof for one ledger row (``ask_id``, ``worktree``, ``asked_at``). Only reads."""
    session = session_of(row.get("ask_id"))
    if session is None:
        return Proof(why="no session in the ask id")
    projects = projects or evidence.default_projects_dir()
    try:
        found = [
            p
            for p in projects.glob(f"*/{session}.jsonl")
            if p.is_file() and not p.is_symlink() and not p.parent.is_symlink()
        ]
        if len(found) != 1:
            return Proof(why="no single saved conversation")
        records = read_records(found[0])
        dispatch = _dispatch_of(records)
        if dispatch is None:
            return Proof(why="no dispatch preamble in the conversation")
        run = (resolve_run or default_run)()
        workers = owned.read_workers(runner or owned.owned_runner, run)
        rows = [w for w in workers if w.get("dispatchId") == dispatch]
        if len(rows) != 1 or rows[0].get("runId", run) != run:
            return Proof(why="the Dispatch is not one worker of this Run")
        worker = rows[0]
        path = probes._list_row_path(worker)
        if path is None:
            return Proof(why="the worker row names no checkout")
        name = Path(path).name
        if name != row.get("worktree") or name == COORDINATOR_DIR:
            return Proof(why="the worker is not in the checkout of the question")
        if relay._project_key(path) != found[0].parent.name:
            return Proof(why="the conversation belongs to another checkout")
        # Orca's short reply names the terminal ``terminal``, its full one ``agentTerminalHandle``.
        handle = worker.get("terminal") or worker.get("agentTerminalHandle")
        tabs = evidence.read_tab_records(tab_dir)
        if not handle or not any(
            t.session_id == session and t.folder == path and t.handle == handle
            for t in tabs
        ):
            return Proof(why="no tab record ties the session to the worker's terminal")
    except probes.BindingError as exc:
        # "no Run bound" or "Orca unavailable (...)"; the flag hint is not for this caller.
        return Proof(why=str(exc).removesuffix(": pass --run <id>"))
    except (owned.OwnedFailure, StandingStateError, OSError, ValueError) as exc:
        return Proof(why=f"unreadable: {type(exc).__name__}")
    return Proof(
        dispatch=dispatch,
        terminal=handle,
        released=worker.get("terminalState") == "released",
        person_typed=person_typed(records, row.get("asked_at")),
        transcript=found[0],
    )
