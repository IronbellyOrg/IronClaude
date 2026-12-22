"""``superclaude asks decide``: build a Decide request, route its result, build a reply, record a send, list sent answers.

Five subcommands that the coordinator runs on each newly relayed Dispatch question (issue 1623,
``refs/watch.md``). Each prints one JSON object (``sent`` prints plain lines) and uses the exit codes
of ``asks decided``: 0 applied, 2 refused with a token, 3 failed. The rule itself lives in
``decision_decide`` (pure functions); this module reads the ledger the way ``asks decided`` does,
writes the run folder and records the outcome as a ``decided`` annotation before it prints anything.
``route`` prints ``answer`` only with ``--live``; without it the result is a draft.
"""

from __future__ import annotations

import dataclasses
import json
import os
import stat
import sys
from pathlib import Path
from typing import Any

import click

from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
from superclaude.cli.engine.state import LockTimeout, write_atomic

from . import decision_decide as dd
from . import decision_record, decision_store
from . import decision_view as view_mod
from .decision_commands import (
    _decided,
    _Failed,
    _read_world,
    _say,
    _Stop,
)
from .decision_fold import Fold, fold
from .decision_store import Failure, coordinator_checkout

DEFAULT_OUT_ROOT = Path(".dev") / "decide"
SENT_QUESTION_CHARS = 60
NO_SENT_LINE = "No Decide answers are waiting for the owner."
UNSENT_HEADING = "Routed but not sent (the worker has not received these):"
DELIVERED_FILE = "delivered.json"  # written in the run folder by ``delivered``
DELIVERED_SCHEMA = "decide-delivered/1"
MAX_MESSAGE_ID_CHARS = 200
_FILE_FLAGS = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC


# ------------------------------------------------------------------------------ the ledger


@dataclasses.dataclass
class _State:
    """One read of the ledger: the Coordinator checkout, the fold and the annotations by ask."""

    root: Path
    ledger: Fold
    classified: dict[str, dict]
    decided: dict[str, list[dict]]

    def row(self, ask_id: str) -> dict | None:
        found = next((r for r in self.ledger.rows if r.ask_id == ask_id), None)
        return None if found is None else dataclasses.asdict(found)


def _load() -> _State:
    """Read every source of the decision ledger; raise ``_Stop`` (exit 3) when it cannot be trusted."""
    git_runner = (
        decision_store.default_git_runner
    )  # looked up now, so a test can replace it
    cwd = Path.cwd()
    checkout = coordinator_checkout(git_runner, cwd)
    if isinstance(checkout, Failure):
        raise _Stop(3, checkout.reason)
    try:
        world = _read_world(git_runner, cwd)
    except _Failed as exc:
        raise _Stop(3, exc.reason) from exc
    ledger = fold(world.pairs)
    classified: dict[str, dict] = {}
    decided: dict[str, list[dict]] = {}
    seen: set[str] = set()
    for event in view_mod.annotations_of(world.pairs):
        event_id = event.get("event_id")
        if event_id in seen:  # a mirror repeats its source's lines
            continue
        seen.add(event_id)
        ask_id = event.get("ask_id")
        if not isinstance(ask_id, str):
            continue
        if event.get("event") == "classified":
            held = classified.get(ask_id)
            if held is None or (event["at"], event_id) > (held["at"], held["event_id"]):
                classified[ask_id] = event
        elif event.get("event") == "decided":
            decided.setdefault(ask_id, []).append(event)
    for lines in decided.values():
        lines.sort(key=lambda e: (str(e.get("at")), str(e.get("event_id"))))
    return _State(checkout.root, ledger, classified, decided)


def _checkout_exists(path: Path) -> bool:
    return path.is_dir()


def _worktree_path(row: dict) -> Path:
    """The folder of the registered checkout the ledger row names, or exit 2 ``worktree_gone``.

    The row holds the folder name of the worker's checkout. Exactly one registered checkout of that
    name that is still on disk will do: when it is gone (a retired worktree read from its mirror) or
    the name is not unique, Decide is not run, so it never reads some other checkout instead.
    """
    listed = decision_store.registered_sources(
        decision_store.default_git_runner, Path.cwd()
    )
    if isinstance(listed, Failure):
        raise _Stop(3, listed.reason)
    hits = [s for s in listed if s.name == row.get("worktree")]
    if len(hits) != 1 or not _checkout_exists(hits[0].root):
        raise _Stop(2, "worktree_gone")
    return hits[0].root


def _classified_by_ask(state: _State) -> dict[str, dict]:
    """Each ask's ``classified`` event with the ledger row's worktree added (``is_repeat`` reads it)."""
    out = {}
    for ask_id, event in state.classified.items():
        row = state.row(ask_id)
        out[ask_id] = {**event, "worktree": row.get("worktree") if row else None}
    return out


def _all_decided(state: _State) -> list[dict]:
    return [e for lines in state.decided.values() for e in lines]


# ---------------------------------------------------------------------------- run folders


def _read_json(path: Path) -> Any:
    """The parsed JSON of a regular, non-symlink file, or None when it is missing or unreadable."""
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC | os.O_NONBLOCK)
    except OSError:
        return None
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            return None
        with os.fdopen(fd, "rb") as handle:
            fd = -1
            return json.loads(handle.read(decision_record.MAX_EVENT_BYTES * 4))
    except (OSError, ValueError):
        return None
    finally:
        if fd >= 0:
            os.close(fd)


def _models_totals(path: Path) -> tuple[int | None, float | None]:
    """``(tokens, seconds)`` summed over the rows of ``models.jsonl``; None for a value no row has."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, ValueError):
        return None, None
    tokens: int | None = None
    seconds: float | None = None
    for line in text.splitlines():
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if not isinstance(row, dict):
            continue
        for key in ("tokens_in", "tokens_out"):
            value = row.get(key)
            if isinstance(value, int) and not isinstance(value, bool):
                tokens = (tokens or 0) + value
        value = row.get("seconds")
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            seconds = (seconds or 0.0) + float(value)
    return tokens, seconds


def _ref_of(path: Path, root: Path) -> str:
    try:
        return str(path.resolve().relative_to(root.resolve()))
    except ValueError:
        return str(path)


# ------------------------------------------------------------------------------ plumbing


def _finish(run) -> None:
    """Run one subcommand body; print its JSON object and exit with its code (the ``decided`` way)."""
    try:
        out = run()
        code = 0
    except _Stop as stop:
        code = stop.code
        out = {
            "status": "refused" if stop.code == 2 else "failed",
            "reason": stop.reason,
            "detail": stop.detail,
        }
    except LockTimeout:
        code, out = 3, {"status": "failed", "reason": "lock_timeout", "detail": None}
    except Exception as exc:  # a signal (BaseException) must still kill the process
        code = 3
        out = {
            "status": "failed",
            "reason": "exception",
            "detail": f"{type(exc).__name__}: {exc}",
        }
    if out is not None:
        _say(**out)
    sys.exit(code)


@click.group("decide")
def decide_group() -> None:
    """Run Decide on a relayed Dispatch question and apply the written escalation rule (issue 1623).

    Subcommands: ``build`` (a request, or a refusal and no draft), ``route`` (record the result and
    say answer or escalate; ``answer`` needs ``--live``), ``reply-text`` (the text to send a worker),
    ``delivered`` (record that the send succeeded) and ``sent`` (the answers the owner has not yet
    seen). Exit 0 applied, 2 refused, 3 failed.
    """


# ---------------------------------------------------------------------------------- build


@decide_group.command("build")
@click.argument("ask_id")
@click.option(
    "--out-root",
    type=click.Path(path_type=Path),
    default=None,
    help="The folder that holds the run folders (default: .dev/decide of the Coordinator checkout).",
)
def build_command(ask_id: str, out_root: Path | None) -> None:
    """Write ``request.json`` for ASK_ID in a new run folder, or refuse with a token and no draft.

    Refusals (exit 2, nothing written): unmatched, not_open, already_decided, no_category,
    bad_quality, multi_question, fewer_than_two_options, no_worktree (the ledger row names no
    worker checkout), worktree_gone (that checkout is not listed by git or not on disk), run_dir_exists.
    The request names the worker's checkout (``origin.worktree``, also printed as ``worktree``): Decide
    reads the files of the question there, and its absolute ``output_dir`` is in this checkout.
    """

    def run() -> dict:
        state = _load()
        row = state.row(ask_id)
        refusal = dd.build_refusal(
            row, state.classified.get(ask_id), state.decided.get(ask_id, [])
        )
        if refusal:
            raise _Stop(2, refusal)
        worktree = _worktree_path(
            row
        )  # before any folder is made: a refusal writes nothing
        root = out_root if out_root is not None else state.root / DEFAULT_OUT_ROOT
        run_id = dd.make_run_id(utc_now(), row.get("code") or "ask")
        run_dir = Path(root) / run_id
        try:
            run_dir.parent.mkdir(parents=True, exist_ok=True)
            run_dir.mkdir()  # new directory only: an existing folder or a planted link is refused
        except FileExistsError as exc:
            raise _Stop(2, "run_dir_exists") from exc
        request = dd.build_request(
            row,
            state.classified[ask_id],
            run_id=run_id,
            output_dir=str(run_dir.resolve()),
            worktree=str(worktree),
        )
        fd = os.open(run_dir / "request.json", _FILE_FLAGS, 0o644)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(request, handle, indent=2)
            handle.write("\n")
        return {
            "status": "built",
            "run_dir": str(run_dir.resolve()),
            "worktree": str(worktree),
            "request": request,
        }

    _finish(run)


# ---------------------------------------------------------------------------------- route


def _decision_row(result: Any) -> dict:
    row = dd._row_of(result)
    return row if row is not None else {}


def _answer_text(label: Any, rationale: Any) -> Any:
    """The text ``route`` stores in the ``decided`` line: the pick, then the rationale."""
    if label and isinstance(rationale, str) and rationale:
        return f"{label}\n\n{rationale}"
    return label


def _request_of(ask_id: str, run_dir: Path) -> dict:
    """The ``request.json`` of RUN_DIR, which must have been built for ASK_ID and for this folder.

    A folder of another ask (or a copied one) is refused ``request_mismatch``, so a pick is never
    recorded or sent under the wrong question."""
    request = _read_json(Path(run_dir) / "request.json")
    if not isinstance(request, dict):
        raise _Stop(2, "no_request")
    origin = request.get("origin")
    origin_ask = origin.get("ask_id") if isinstance(origin, dict) else None
    if origin_ask != ask_id or request.get("run_id") != Path(run_dir).name:
        raise _Stop(2, "request_mismatch")
    return request


@decide_group.command("route")
@click.argument("ask_id")
@click.option(
    "--run-dir",
    "run_dir",
    required=True,
    type=click.Path(path_type=Path),
    help="The run folder that `build` made and Decide wrote its result into.",
)
@click.option(
    "--live",
    is_flag=True,
    help="Allow the route `answer`. Without it every result is a draft (reason shadow_phase).",
)
@click.option(
    "--dry-run", is_flag=True, help="Record nothing; print what would be recorded."
)
def route_command(ask_id: str, run_dir: Path, live: bool, dry_run: bool) -> None:
    """Apply the escalation rule to Decide's result for ASK_ID and record it as a ``decided`` line.

    Prints ``route`` (answer or escalate), the ``reason`` token, ``would_route`` (the route with the
    live gate ignored), the matched reserved entry and, only for the route ``answer``, the
    ``reply_text`` to send. The line is written before anything is printed; the same call again
    adds nothing. Exit 2 (nothing recorded): unmatched, not_open, no_request, request_mismatch
    (the folder was built for another ask).
    """

    def run() -> dict:
        state = _load()
        row = state.row(ask_id)
        if row is None:
            raise _Stop(2, "unmatched")
        if row.get("status") != "open":
            raise _Stop(2, "not_open")
        request = _request_of(ask_id, run_dir)
        result = _read_json(run_dir / "result.json")
        result = result if isinstance(result, dict) else None
        classified = state.classified.get(ask_id) or {}
        fields = classified.get("fields") if isinstance(classified, dict) else None
        fields = fields if isinstance(fields, dict) else {}
        options = [o for o in fields.get("options") or [] if isinstance(o, dict)]
        depth = result.get("depth") if result else None
        pipeline = depth if depth in decision_record.PIPELINES else "standard"
        config = (
            result.get("config")
            if result and isinstance(result.get("config"), str) and result["config"]
            else dd.CONFIG
        )
        attempt = Path(run_dir).name
        repeat = dd.is_repeat(
            row,
            _classified_by_ask(state),
            _all_decided(state),
            attempt,
            pipeline=pipeline,
            config=config,
        )
        facts = {
            "kind": row.get("kind"),
            "dispatch": row.get("dispatch"),
            "category": classified.get("category"),
            "quality": fields.get("quality") or [],
            "question": fields.get("question") or row.get("question"),
            "option_labels": [str(o.get("label") or "") for o in options],
            "option_effects": [str(o.get("effect") or "") for o in options],
            "multi_select": bool(fields.get("multi_select")),
            "repeat": repeat,
            "result": result,
            "request": request,
            "recommend": fields.get("recommend"),
            "worker_confidence": None,  # the ask block carries no confidence (see the plan)
            "live": live,
        }
        outcome = dd.route(facts)
        decision = _decision_row(result)
        rationale = decision.get("rationale")
        label = outcome["pick_label"]
        answer = _answer_text(label, rationale)
        tokens, seconds = _models_totals(Path(run_dir) / "models.jsonl")
        recorded = {
            "pipeline": pipeline,
            "config": config,
            "attempt": attempt,
            "status": "succeeded"
            if result and result.get("state") == "READY"
            else "failed",
            "tokens": tokens,
            "seconds": seconds,
            "result_ref": _ref_of(Path(run_dir) / "result.json", state.root)
            if result is not None
            else None,
            "route": outcome["route"],
            "reason": outcome["reason"],
            "would_route": outcome["would_route"],
            "confidence": outcome["confidence"],
            "pick": outcome["pick_label"],
        }
        status = "dry_run"
        if not dry_run:
            done = _decided(
                ask_id,
                recorded,
                None,
                decision_store.default_git_runner,
                utc_now(),
                answer_text=answer,
            )
            status = (
                "applied"
                if done["status"] in ("applied", "duplicate")
                else done["status"]
            )
        reply = None
        if outcome["route"] == "answer":
            reply = dd.reply_text(
                "decide",
                pick=label,
                confidence=outcome["confidence"],
                rationale=rationale,
            )
        return {
            "status": status,
            "route": outcome["route"],
            "reason": outcome["reason"],
            "would_route": outcome["would_route"],
            "would_reason": outcome["would_reason"],
            "matched": outcome["matched"],
            "pick": label,
            "confidence": outcome["confidence"],
            "reply_text": reply,
        }

    _finish(run)


# ------------------------------------------------------------------------------ reply-text


@decide_group.command("reply-text")
@click.argument("ask_id")
@click.option(
    "--kind",
    type=click.Choice(list(dd.REPLY_KINDS)),
    required=True,
    help="decide (a recorded live answer), fact (a cited fact) or owner (the owner's recorded words).",
)
@click.option("--run-dir", "run_dir", type=click.Path(path_type=Path), default=None)
@click.option("--fact", "fact", default=None, help="The fact, for --kind fact.")
@click.option(
    "--source",
    "sources",
    multiple=True,
    help="A citation (path:line or a link) of the fact; repeat it. Needed for --kind fact.",
)
def reply_text_command(
    ask_id: str,
    kind: str,
    run_dir: Path | None,
    fact: str | None,
    sources: tuple[str, ...],
) -> None:
    """Print the text to send a worker with ``orca orchestration reply`` (in a JSON object).

    ``decide`` needs ``--run-dir`` and the route ``answer`` recorded for that run (so a draft is
    never sent). ``fact`` needs ``--fact`` and at least one ``--source``. ``owner`` quotes the
    answer the ledger applies. Exit 2 (refused): unmatched, not_routed_answer, no_request,
    request_mismatch, record_changed (the folder no longer gives the recorded answer), or a
    token of the reply text (no_source, no_fact, not_answered, confidence_not_high, no_pick).
    """

    def run() -> dict:
        state = _load()
        row = state.row(ask_id)
        if row is None:
            raise _Stop(2, "unmatched")
        try:
            if kind == "decide":
                text = dd.reply_text("decide", **_decide_parts(state, ask_id, run_dir))
            elif kind == "fact":
                text = dd.reply_text("fact", fact=fact, sources=list(sources))
            else:
                resolved = next(
                    (r for r in state.ledger.resolved if r.ask_id == ask_id), None
                )
                text = dd.reply_text("owner", resolved=resolved)
        except dd.ReplyRefused as refusal:
            raise _Stop(2, refusal.reason) from refusal
        return {"status": "built", "kind": kind, "ask_id": ask_id, "text": text}

    _finish(run)


def _decide_parts(state: _State, ask_id: str, run_dir: Path | None) -> dict:
    """Pick, confidence and rationale of Decide's result, once the route ``answer`` is recorded."""
    if run_dir is None:
        raise _Stop(2, "no_request")
    attempt = Path(run_dir).name
    lines = [e for e in state.decided.get(ask_id, []) if e.get("attempt") == attempt]
    if not lines or lines[-1].get("route") != "answer":
        raise _Stop(2, "not_routed_answer")
    request = _request_of(ask_id, run_dir)
    result = _read_json(Path(run_dir) / "result.json")
    if not isinstance(result, dict):
        raise _Stop(2, "no_request")
    _, label, confidence = dd._pick({"result": result, "request": request})
    rationale = _decision_row(result).get("rationale")
    # the files changed after route recorded the answer (pick and rationale)
    if _answer_text(label, rationale) != lines[-1].get("answer"):
        raise _Stop(2, "record_changed")
    return {"pick": label, "confidence": confidence, "rationale": rationale}


# ------------------------------------------------------------------------------ delivered


def _run_dir_of(state: _State, line: dict) -> Path | None:
    """The run folder a ``decided`` line points at (its ``result_ref`` is ``<folder>/result.json``).

    The folder must carry the line's own attempt as its name, so a ref that points elsewhere finds
    no delivery note."""
    ref, attempt = line.get("result_ref"), line.get("attempt")
    if not (isinstance(ref, str) and ref and isinstance(attempt, str)):
        return None
    path = Path(ref)
    folder = (path if path.is_absolute() else state.root / path).parent
    return folder if folder.name == attempt else None


def _is_delivered(state: _State, line: dict) -> bool:
    """True when the run folder of ``line`` holds a delivery note written for that ask and attempt."""
    folder = _run_dir_of(state, line)
    if folder is None:
        return False
    note = _read_json(folder / DELIVERED_FILE)
    return (
        isinstance(note, dict)
        and note.get("ask_id") == line.get("ask_id")
        and note.get("attempt") == line.get("attempt")
        and isinstance(note.get("message_id"), str)
        and note["message_id"] != ""
    )


@decide_group.command("delivered")
@click.argument("ask_id")
@click.option(
    "--run-dir",
    "run_dir",
    required=True,
    type=click.Path(path_type=Path),
    help="The run folder of the answer that was sent.",
)
@click.option(
    "--message-id",
    "message_id",
    required=True,
    help="The id of the worker message that the reply answered.",
)
def delivered_command(ask_id: str, run_dir: Path, message_id: str) -> None:
    """Record that the recorded Decide answer for ASK_ID was sent to the worker.

    Run it only after the send succeeded (``orca orchestration reply`` exited 0). It writes
    ``delivered.json`` in the run folder (a temporary file renamed into place, so an interrupted
    write leaves no half note: a missing, empty or cut note is simply written again); the same call
    again adds nothing. ``sent`` lists an
    answer as sent only when this note exists. Exit 2 (nothing written): unmatched, no_request,
    request_mismatch, not_routed_answer (no recorded route ``answer`` for this run), bad_message_id,
    delivered_conflict (a note of another ask or attempt is in the way).
    """

    def run() -> dict:
        state = _load()
        if state.row(ask_id) is None:
            raise _Stop(2, "unmatched")
        _request_of(ask_id, run_dir)
        attempt = Path(run_dir).name
        lines = [
            e for e in state.decided.get(ask_id, []) if e.get("attempt") == attempt
        ]
        if not lines or lines[-1].get("route") != "answer":
            raise _Stop(2, "not_routed_answer")
        message = message_id.strip()
        if not message or len(message) > MAX_MESSAGE_ID_CHARS:
            raise _Stop(2, "bad_message_id")
        note = {
            "schema": DELIVERED_SCHEMA,
            "ask_id": ask_id,
            "attempt": attempt,
            "message_id": message,
            "at": iso_utc(utc_now()),
        }
        target = Path(run_dir) / DELIVERED_FILE
        status = "recorded"
        held = _read_json(
            target
        )  # None when missing, empty or cut by an interrupted write
        if isinstance(held, dict) and (
            held.get("ask_id") not in (None, ask_id)
            or held.get("attempt") not in (None, attempt)
        ):
            raise _Stop(
                2, "delivered_conflict"
            )  # a whole note of another ask or attempt
        if (
            isinstance(held, dict)
            and held.get("ask_id") == ask_id
            and held.get("attempt") == attempt
            and isinstance(held.get("message_id"), str)
            and held["message_id"]
        ):
            status, message = "duplicate", held["message_id"]
        else:
            # a missing or damaged note is replaced whole: write a temporary file in the folder and
            # publish it with one rename, so an interrupted write leaves nothing that blocks a retry
            write_atomic(target, note)
        return {
            "status": status,
            "ask_id": ask_id,
            "attempt": attempt,
            "message_id": message,
        }

    _finish(run)


# ------------------------------------------------------------------------------------ sent


def _unsent_line(row: dict, line: dict) -> str:
    question = " ".join(str(row.get("question") or "").split())[:SENT_QUESTION_CHARS]
    date = str(line.get("at") or "")[:10]
    return (
        f'Decide answered {row.get("code")} ({question}) with "{line.get("pick")}" on {date}, '
        "but no send is recorded, so the worker may still be waiting. Send it or relay the "
        "question, then record the send with `superclaude asks decide delivered`."
    )


def _sent_line(row: dict, line: dict) -> str:
    question = " ".join(str(row.get("question") or "").split())[:SENT_QUESTION_CHARS]
    date = str(line.get("at") or "")[:10]
    return (
        f'Decide answered {row.get("code")} ({question}): sent "{line.get("pick")}" '
        f"with high confidence on {date}. A recommendation, not your decision; tell the "
        "coordinator the new answer to overrule it."
    )


def sent_lines(state: _State, since: str | None) -> list[str]:
    """The lines of ``asks decide sent``: open asks whose latest route is ``answer`` and whose send
    is recorded, plus asks with a recorded send of a route ``answer`` line at or after ``since``
    (inclusive; an ask closed since is shown once). The time that counts is the ``at`` of the
    ``decided`` line, never the owner's. A routed answer with no recorded send is not listed here:
    see ``unsent_lines``."""
    out: list[tuple[str, str, str]] = []
    for row in state.ledger.rows:
        lines = state.decided.get(row.ask_id, [])
        if not lines:
            continue
        info = dataclasses.asdict(row)
        latest = lines[-1]
        listed = (
            row.status == "open"
            and latest.get("route") == "answer"
            and _is_delivered(state, latest)
        )
        recent = [
            e
            for e in lines
            if e.get("route") == "answer"
            and since is not None
            and str(e.get("at")) >= since
            and _is_delivered(state, e)
        ]
        if listed:
            chosen = latest
        elif recent:
            chosen = recent[-1]
        else:
            continue
        out.append((str(chosen.get("at")), row.ask_id, _sent_line(info, chosen)))
    return [line for _, _, line in sorted(out)]


def unsent_lines(state: _State) -> list[str]:
    """Open asks whose latest ``decided`` line routes ``answer`` but has no recorded send."""
    out: list[tuple[str, str, str]] = []
    for row in state.ledger.rows:
        lines = state.decided.get(row.ask_id, [])
        latest = lines[-1] if lines else None
        if (
            latest is None
            or row.status != "open"
            or latest.get("route") != "answer"
            or _is_delivered(state, latest)
        ):
            continue
        info = dataclasses.asdict(row)
        out.append((str(latest.get("at")), row.ask_id, _unsent_line(info, latest)))
    return [line for _, _, line in sorted(out)]


@decide_group.command("sent")
@click.option(
    "--since",
    "since",
    default=None,
    help="UTC time (like 2026-12-22T12:00:00Z) of the previous owner report; includes answers "
    "recorded at or after it.",
)
def sent_command(since: str | None) -> None:
    """Print the Decide answers the owner has not yet seen, one plain line each.

    Lists every open ask whose latest ``decided`` route is ``answer`` and whose send ``delivered``
    recorded (until the owner answers or withdraws it) and every such ask with a route ``answer``
    line recorded at or after ``--since``. Open asks routed to ``answer`` with no recorded send come
    after them under the heading "Routed but not sent", so they are not lost. Prints "No Decide
    answers are waiting for the owner." when there are none of either. Exit 0, or 3 when the
    ledger cannot be read, 2 for a bad ``--since``.
    """
    stamp: str | None = None
    if since is not None:
        parsed = parse_time(since)
        if parsed is None:
            _say(status="refused", reason="bad_since", detail=since)
            sys.exit(2)
        stamp = iso_utc(parsed)
    try:
        state = _load()
        lines = sent_lines(state, stamp)
        unsent = unsent_lines(state)
    except _Stop as stop:
        _say(status="failed", reason=stop.reason, detail=stop.detail)
        sys.exit(stop.code)
    if unsent:
        lines = [*lines, UNSENT_HEADING, *unsent]
    click.echo("\n".join(lines) if lines else NO_SENT_LINE)
