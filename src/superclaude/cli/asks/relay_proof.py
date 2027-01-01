"""Check a relayed Ruling against the owner's own message (issue 1323). Read-only.

``halt_codes`` names the stop each task is in; ``verify`` finds the owner's acceptance of those
stops in the coordinator's saved conversation. It does not authenticate a person: a program of the
same system user can write that record. The order rule is that of ``eligible_rulings`` in the implement skill's ``unattended_report.py``,
restated here because installed skill scripts cannot be imported.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path

from superclaude.cli.engine.digest import project_folder_key
from superclaude.cli.sweep.asks import unwrap_paste

from . import decision_store
from .decide_worker import _persons, prompt_text
from .decision_commands import _owner_record, _Stop
from .decision_match import refuse_machine_record

TASK_RE = re.compile(r"T[0-9A-Za-z.-]+")
# the ``start``, ``blocked`` and ``halt`` row forms of the implement skill's refs/ledger.md
_ROWS = {
    "start": re.compile(r"T[0-9A-Za-z.-]+: start sha=([0-9a-f]{40}|nogit)"),
    "blocked": re.compile(
        r"T[0-9A-Za-z.-]+: blocked verdict=(compliant|missing|extra|misunderstood|cannot-verify)"
        r" ac=[^ ]+ evidence=.+ extras=lint:(pass|fail|skip),typecheck:(pass|fail|skip),"
        r"test:(pass|fail|skip|unrelated-red) files=.+"
    ),
    "halt": re.compile(r"T[0-9A-Za-z.-]+: halt review=[2-5] reason=[a-z][a-z-]*"),
}


_NAME_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")  # a plain file name, no separator
_REPLY_RE = re.compile(r"accept (t[0-9a-z.-]+) (h-[0-9a-f]{8}) (.+)")
_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}T")


class Refused(Exception):
    """A check that did not pass: exit 2 (refused) or 3 (could not tell), with its reason word."""

    def __init__(self, reason: str, detail: str | None = None, code: int = 2):
        super().__init__(reason)
        self.reason, self.detail, self.code = reason, detail, code


def halt_codes(ledger: Path, tasks: tuple[str, ...]) -> dict[str, str]:
    """``{task: "h-<8 hex>"}`` for the stop each task is in now, else ``not_halted``.

    The code is made from ledger bytes alone (no clock, no file time): the header, the run folder,
    the task, its latest ``blocked`` line, the ``halt`` line after it and the count of ``blocked``
    lines, so another run and a later stop of the same task get other codes.
    """
    if not tasks or not all(TASK_RE.fullmatch(t) for t in tasks):
        raise Refused("bad_request", "task ids look like T2")
    path = Path(os.path.abspath(ledger))
    try:
        lines = path.read_bytes().decode("utf-8").split("\n")
    except (OSError, UnicodeError) as exc:
        raise Refused("ledger_unreadable", str(path), 3) from exc
    return {task: _code(lines, path.parent.name, task) for task in tasks}


def _code(lines: list[str], folder: str, task: str) -> str:
    mine: list[tuple[str, str]] = []
    row = re.compile(
        rf"{re.escape(task)}: (start|blocked|complete|Ruling:|retry|halt) "
    )
    for line in lines:
        if not line.lstrip().startswith(f"{task}:"):
            continue
        known = row.match(line)
        # a tab, an indent or an unknown word is a row nobody else can read either
        kind = known[1].rstrip(":") if known else "malformed"
        if kind == "start" and _ROWS["start"].fullmatch(line):
            mine = []  # only the records after the latest start count
        else:
            mine.append((kind, line))
    kinds = [kind for kind, _ in mine]

    def refuse(why: str) -> Refused:
        return Refused("not_halted", f"{task}: {why}")

    if "malformed" in kinds or any(
        k in _ROWS and not _ROWS[k].fullmatch(line) for k, line in mine
    ):
        raise refuse("a line of this task is cut short or malformed")
    if "blocked" not in kinds:
        raise refuse("no blocked line after its latest start")
    last = len(kinds) - 1 - kinds[::-1].index("blocked")
    after = mine[last + 1 :]
    # a Ruling counts only after the halt, when the task has one (eligible_rulings)
    halted = next((i for i, (kind, _) in enumerate(after) if kind == "halt"), None)
    ruled_from = after if halted is None else after[halted:]
    if any(k == "complete" for k, _ in after) or any(
        k == "Ruling" for k, _ in ruled_from
    ):
        raise refuse("completed or ruled after the latest blocked line")
    halts = [line for kind, line in after if kind == "halt"]
    if not halts and ("retry" in kinds or "halt" in kinds):
        raise refuse("no halt line after the latest blocked line")
    seed = [lines[0], folder, task, mine[last][1], *halts[-1:]]
    seed.append(str(sum(_is_blocked(line, task) for line in lines)))
    return "h-" + hashlib.sha256("\n".join(seed).encode("utf-8")).hexdigest()[:8]


def _is_blocked(line: str, task: str) -> bool:
    return line.startswith(f"{task}: blocked ")


def verify(
    session: str,
    record_id: str,
    ledger: Path,
    tasks: tuple[str, ...],
    quote_file: Path,
    cwd: Path,
) -> str:
    """The one-line ``what`` piece of a proven relay, else ``Refused``."""
    if not (_NAME_RE.fullmatch(session) and _NAME_RE.fullmatch(record_id)):
        raise Refused("bad_request", "the session and record ids are plain names")
    codes = halt_codes(ledger, tasks)
    try:
        quote = quote_file.read_bytes().decode("utf-8")
    except (OSError, UnicodeError) as exc:
        raise Refused("quote_unreadable", str(quote_file), 3) from exc
    record, before = _find(_transcript(session, cwd), record_id)
    message = _owner_message(record)
    lines = _accepted(message, _shown(before), codes)
    if " ".join(quote.split()) != " ".join(message.split()):
        raise Refused("quote_mismatch", "the quote is not the whole reply")
    date = str(record["timestamp"])[:10]
    return f'relay-proof={session}/{record_id} date={date} quote="{"; ".join(lines)}"'


def _transcript(session: str, cwd: Path) -> tuple[Path, Path]:
    """The transcript of ``session`` in the project's Coordinator checkout, and that checkout."""
    found = decision_store.coordinator_checkout(decision_store.default_git_runner, cwd)
    if not isinstance(found, decision_store.Checkout):
        raise Refused(found.reason, "no single Coordinator checkout from here", 3)
    folder = Path.home() / ".claude" / "projects" / project_folder_key(found.root)
    if folder.is_symlink():
        raise Refused("no_transcript", "the project folder is a symbolic link")
    return folder / f"{session}.jsonl", found.root


def _find(where: tuple[Path, Path], record_id: str) -> tuple[dict, list[dict]]:
    """The record ``record_id``, which occurs once, and the records before it."""
    path, checkout = where
    try:
        _, shown = _owner_record(path, record_id, checkout)
    except _Stop as exc:
        reason = (
            "record_not_found" if exc.reason == "record_not_found" else "no_transcript"
        )
        raise Refused(reason, exc.detail) from exc
    found: list[dict] = []
    before: list[dict] = []
    with shown.open("rb") as handle:
        for raw in handle:
            try:
                parsed = json.loads(raw)
            except (ValueError, RecursionError):
                continue
            if not isinstance(parsed, dict):
                continue
            if parsed.get("uuid") == record_id:
                found.append(parsed)
            elif not found:
                before.append(parsed)
    if len(found) != 1:
        raise Refused("record_repeated", f"{len(found)} records hold the id")
    return found[0], before


def _owner_message(record: dict) -> str:
    """The text of a record a person sent, else ``not_owner_message``. A missing field refuses."""
    attachment = record.get("attachment")
    if record.get("type") == "user":
        origin, sent = (
            record.get("origin"),
            record.get("promptSource") in ("typed", "queued"),
        )
    elif record.get("type") == "attachment" and isinstance(attachment, dict):
        origin, sent = (
            attachment.get("origin"),
            attachment.get("type") == "queued_command",
        )
    else:
        origin, sent = None, False
    text = prompt_text(record)  # empty for meta, side chain, summary and tool result
    message = unwrap_paste(text).strip()
    if not (
        sent
        and isinstance(origin, dict)
        and origin.get("kind") == "human"
        and _DATE_RE.match(str(record.get("timestamp")))
        and _persons(text)
        and _persons(message)
        and refuse_machine_record(text) is None
        and refuse_machine_record(message) is None
    ):
        raise Refused("not_owner_message", "the record is not a person's own message")
    return message


def _norm(line: str) -> str:
    """Spacing, letter case and one trailing period do not count."""
    return " ".join(line.split()).casefold().removesuffix(".").rstrip()


def _shown(records: list[dict]) -> set[str]:
    """Every ``reply:`` line the coordinator showed, normalised and without ``reply:``."""
    shown: set[str] = set()
    for record in records:
        message = record.get("message")
        if record.get("type") != "assistant" or record.get("isSidechain"):
            continue
        content = message.get("content") if isinstance(message, dict) else None
        if isinstance(content, str):
            content = [{"type": "text", "text": content}]
        for block in content if isinstance(content, list) else []:
            if not (isinstance(block, dict) and block.get("type") == "text"):
                continue
            for line in str(block.get("text")).splitlines():
                line = _norm(line)
                if line.startswith("reply: ") and _REPLY_RE.fullmatch(line[7:]):
                    shown.add(line[7:])
    return shown


def _accepted(message: str, shown: set[str], codes: dict[str, str]) -> list[str]:
    """The reply lines, when the whole message accepts each task's current stop and nothing else."""
    for task, code in codes.items():
        start = f"accept {task.casefold()} {code} "
        if not any(line.startswith(start) for line in shown):
            raise Refused("question_not_shown", f"{task}: no reply line with {code}")
    lines = [line.strip() for line in message.splitlines() if line.strip()]
    given = [_norm(line) for line in lines]
    if len(set(given)) != len(given):
        raise Refused("not_an_acceptance", "a reply line is repeated")
    for line in given:
        match = _REPLY_RE.fullmatch(line)
        if line not in shown or not match or len(match[3].split()) < 2 or " — " in line:
            raise Refused("not_an_acceptance", "a line is not a shown reply line")
    for task, code in codes.items():
        start = f"accept {task.casefold()} {code} "
        if sum(line.startswith(start) for line in given) != 1:
            raise Refused("not_an_acceptance", f"{task}: not accepted with {code}")
    return lines
