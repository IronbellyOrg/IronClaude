"""``superclaude asks decide``: build a Decide request, route its result, reply, list, and keep the side-by-side results.

Ten subcommands. The coordinator runs them on each newly relayed question
(``refs/watch.md``): six for the Decide step (issues 1623 and 1685) and four ``shadow-`` ones for the trial
beside the person (issue 917). Each prints one JSON object (``sent`` and ``shadow-status`` print
plain lines) and uses the exit codes
of ``asks decided``: 0 applied, 2 refused with a token, 3 failed. The rule itself lives in
``decision_decide`` (pure functions); this module reads the ledger the way ``asks decided`` does,
writes the run folder and records the outcome as a ``decided`` annotation before it prints anything.
``shadow-status``, ``shadow-pair``, ``shadow-map`` and ``shadow-record`` (issue 917) run the trial
beside the person; the last writes one line into the worker's checkout.
``route`` prints ``answer`` only with ``--live``; without it the result is a draft.
"""

from __future__ import annotations

import dataclasses
import json
import os
import re
import stat
import subprocess
import sys
from pathlib import Path
from typing import Any

import click

from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
from superclaude.cli.engine.orca import orca_runner
from superclaude.cli.engine.state import LockTimeout, locked, write_atomic

from . import decide_worker, decision_record, decision_shadow, decision_store
from . import decision_decide as dd
from . import decision_view as view_mod
from .decision_commands import (
    _decided,
    _Failed,
    _read_world,
    _say,
    _Stop,
    _stop_for,
)
from .decision_fold import Fold, fold
from .decision_store import Failure, coordinator_checkout
from .policy import ASK_TYPE, checked_runner

# The only runner here that types into a terminal; the policy checks each argv first.
type_runner = checked_runner(ASK_TYPE, lambda: orca_runner)

TYPED_FILE = (
    "typed.json"  # written in the run folder by ``type-answer`` before it types
)
TYPED_SCHEMA = "decide-typed/1"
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
    human: dict[str, str]  # the mapped option of the person's words (``shadow-map``)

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
    human: dict[str, str] = {}
    for (
        _,
        result,
    ) in world.pairs:  # an open-set event: the annotation list leaves it out
        for event in result.events:
            if event.get("event") == "human_option":
                human.setdefault(event.get("ask_id"), event.get("option"))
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
    return _State(checkout.root, ledger, classified, decided, human)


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
    except (OSError, ValueError, RecursionError):
        return None
    finally:
        if fd >= 0:
            os.close(fd)


_PATH_STEP = "Remove or rename that path, then run build again."
_FOLDER_STEP = (
    "Check whether a Decide run is still working in the folder; when none is and nothing "
    "in it is needed, move the folder out of the out-root and run build again."
)
_BUILD_LOCK = "build.lock"  # one name for the link check and the lock call


def _unusable_out_root(root: Path) -> str | None:
    """Why ``build`` may not open the out-root or its lock file ``build.lock``, else None.

    A check followed by an open (``locked``), not atomic. A link is never followed, dangling or not:
    not the out-root, not its lock file and not a folder above the out-root. A folder directly
    under ``/`` is not checked (a system alias such as ``/tmp`` or ``/var`` on macOS).
    """
    lock = root / _BUILD_LOCK
    if ".." in root.parts:  # abspath would drop it as text while the open follows it
        return f"{root} has a '..' part, so the folders above it cannot be checked."
    for folder in reversed(list(Path(os.path.abspath(root)).parents)[:-2]):
        if folder.is_symlink():
            return f"{folder} is a symbolic link."
    if os.path.islink(root):
        return f"{root} is a symbolic link."
    if os.path.lexists(root) and not root.is_dir():
        return f"{root} is not a folder."
    if os.path.islink(lock):
        return f"{lock} is a symbolic link."
    if os.path.lexists(lock) and not lock.is_file():
        return f"{lock} is not a regular file."
    return None


def _result_present(run_dir: Path, request: dict | None) -> bool:
    """Whether the intact run folder ``run_dir`` holds a result; exit 2 for one that is not intact.

    Intact: a real folder whose ``request.json`` equals ``request`` (None when ``run_dir`` is a
    link) and that holds nothing else, or a readable ``result.json``. Nothing in it is changed.
    """
    result = run_dir / "result.json"
    if request is None:
        why = "it is a symbolic link"
    elif not run_dir.is_dir():
        why = "it is not a folder"
    elif (stored := _read_json(run_dir / "request.json")) is None:
        why = "its request.json is missing, a link or not readable JSON"
    elif stored != request:
        why = "its request.json is not the request this question gives now"
    elif os.path.lexists(result):  # lexists: a link is seen, never followed
        if isinstance(_read_json(result), dict):
            return True
        why = "its result.json is a link or not a JSON object"
    elif os.listdir(run_dir) == ["request.json"]:
        return False
    else:
        why = (
            "a Decide run started there and recorded no result, or something else wrote "
            "into it"
        )
    raise _Stop(2, "run_dir_exists", f"{run_dir}: {why}. {_FOLDER_STEP}")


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
        except (ValueError, RecursionError):
            continue
        if not isinstance(row, dict):
            continue
        # a pipeline row counts the cache apart and calls the time `wall_s`
        new = row.get("schema") == "decide-models/1"
        counters = ("tokens_in", "tokens_out")
        if new:
            counters += ("tokens_cache_read", "tokens_cache_write")
        for key in counters:
            value = row.get(key)
            if isinstance(value, int) and not isinstance(value, bool):
                tokens = (tokens or 0) + value
        value = row.get("wall_s" if new else "seconds")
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
    """Run Decide on a relayed question and apply the written escalation rule (issue 1623).

    ``shadow-status``, ``shadow-pair``, ``shadow-map`` and ``shadow-record`` run the trial beside
    the person and keep its results (issue 917).

    Subcommands: ``build`` (a request in a new run folder, the run folder it already made, or a
    refusal and no draft), ``route`` (record the result and
    say answer or escalate; ``answer`` needs ``--live``), ``reply-text`` (the text to send a worker),
    ``type-answer`` (type the answer to a screen question into the worker's idle terminal),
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
@click.option(
    "--depth",
    type=click.Choice(list(dd.DEPTHS)),
    default=None,
    help="Switched off for now (depth_not_ready): every run is built as v0.",
)
def build_command(ask_id: str, out_root: Path | None, depth: str | None) -> None:
    """Write ``request.json`` for ASK_ID in a new run folder, or return the one it already has.

    When the out-root already holds one run folder of this question and depth and no result is
    recorded, that folder is returned with ``reused`` true and no run folder and no request is
    written: ``result_present`` is false when it holds only its request and true when it holds a
    readable result (go to ``route``, start no run). A build takes the lock file ``build.lock`` in
    the out-root.

    Refusals (exit 2, no run folder and no request is written): unmatched, not_open,
    already_decided, no_category,
    bad_quality, multi_question, fewer_than_two_options, no_worktree (the ledger row names no
    worker checkout), worktree_gone (that checkout is not listed by git or not on disk), run_dir_exists,
    depth_not_ready (``--depth`` was given: the deeper paths are switched off and every request is
    built as ``v0``, whatever the ask's category).
    ``run_dir_exists`` covers a run folder that cannot be reused (a link, a missing or unreadable
    request, a request of another question, a run that started and recorded no result, a damaged
    result, more than one folder), an out-root or lock file that is a link or of the wrong kind, and
    an out-root below a linked folder (a folder directly under ``/`` is not checked) or with a
    ``..`` part; ``detail`` names the path and what to do next.
    The request names the worker's checkout (``origin.worktree``, also printed as ``worktree``): Decide
    reads the files of the question there, and its absolute ``output_dir`` is in this checkout.
    """

    def run() -> dict:
        if depth and not dd.DEPTHS_READY:
            raise _Stop(2, "depth_not_ready")
        state = _load()
        row = state.row(ask_id)
        wanted = depth or dd.default_depth(state.classified.get(ask_id))
        refusal = dd.build_refusal(
            row, state.classified.get(ask_id), state.decided.get(ask_id, []), wanted
        )
        if refusal:
            raise _Stop(2, refusal)
        worktree = _worktree_path(
            row
        )  # before any folder is made: a refusal writes nothing
        root = out_root if out_root is not None else state.root / DEFAULT_OUT_ROOT
        unusable = _unusable_out_root(Path(root))
        if unusable:
            raise _Stop(2, "run_dir_exists", f"{unusable} {_PATH_STEP}")

        def request_for(run_dir: Path) -> dict:
            return dd.build_request(
                row,
                state.classified[ask_id],
                run_id=run_dir.name,
                output_dir=str(run_dir.resolve()),
                worktree=str(worktree),
                depth=wanted,
            )

        def built(run_dir: Path, request: dict, **more) -> dict:
            return {
                "status": "built",
                "run_dir": str(run_dir.resolve()),
                "worktree": str(worktree),
                "request": request,
                **more,
            }

        # One lock for the search, the new folder and its request: two builds never make one each.
        with locked(Path(root) / _BUILD_LOCK, _BUILD_LOCK):
            code = row.get("code")
            # Without a ledger code the folders are named ``ask`` for every question: none is reused.
            named = re.compile(
                rf"\d{{8}}T\d{{6}}Z-{re.escape(code or '')}-{re.escape(wanted)}"
            )
            # A link of that name stays in the search and is refused; a plain file is no run folder.
            found = sorted(
                p
                for p in Path(root).iterdir()
                if code and named.fullmatch(p.name) and (p.is_symlink() or p.is_dir())
            )
            if len(found) > 1:
                paths = ", ".join(str(p) for p in found)
                raise _Stop(
                    2,
                    "run_dir_exists",
                    f"{paths}: more than one run folder of this question and depth. {_FOLDER_STEP}",
                )
            if found:
                run_dir = found[0]
                request = None if run_dir.is_symlink() else request_for(run_dir)
                present = _result_present(run_dir, request)
                return built(run_dir, request, reused=True, result_present=present)
            run_dir = Path(root) / dd.make_run_id(utc_now(), code or "ask", wanted)
            try:
                run_dir.mkdir()  # new directory only: an existing folder or a planted link is refused
            except FileExistsError as exc:
                raise _Stop(2, "run_dir_exists") from exc
            request = request_for(run_dir)
            fd = os.open(run_dir / "request.json", _FILE_FLAGS, 0o644)
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                json.dump(request, handle, indent=2)
                handle.write("\n")
            return built(run_dir, request)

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
@click.option(
    "--timed-out",
    is_flag=True,
    help="Record a run that left no result.json as timed_out, when you give up on it.",
)
def route_command(
    ask_id: str, run_dir: Path, live: bool, dry_run: bool, timed_out: bool
) -> None:
    """Apply the escalation rule to Decide's result for ASK_ID and record it as a ``decided`` line.

    Prints ``route`` (answer or escalate), the ``reason`` token, ``would_route`` (the route with the
    live gate ignored), the matched reserved entry and, only for the route ``answer``, the
    ``delivery``: ``reply`` for a Dispatch ask, with the ``reply_text`` to send, or ``type`` for a
    screen question. Only an asker proven to be a worker of this coordinator can get ``answer``.
    The line is written before anything is printed; the same call again
    adds nothing. With no result.json and no --timed-out nothing is written (status not_ready),
    and a later call records the real result. An ask that is no longer open gets a draft with the reason ask_closed, when the
    folder holds a result or --timed-out is given. Exit 2 (nothing recorded): unmatched, not_open
    (a closed ask with neither), no_request, request_mismatch (the folder was built for another
    ask).
    """

    def run() -> dict:
        state = _load()
        row = state.row(ask_id)
        if row is None:
            raise _Stop(2, "unmatched")
        closed = row.get("status") != "open"
        result = _read_json(run_dir / "result.json")
        result = result if isinstance(result, dict) else None
        if closed and result is None and not timed_out:
            raise _Stop(2, "not_open")
        request = _request_of(ask_id, run_dir)
        classified = state.classified.get(ask_id) or {}
        fields = classified.get("fields") if isinstance(classified, dict) else None
        fields = fields if isinstance(fields, dict) else {}
        options = [o for o in fields.get("options") or [] if isinstance(o, dict)]
        # what the result says, else what the run folder's request asked for
        built = request.get("config")
        built = built if isinstance(built, str) and built else dd.CONFIG
        depth = result.get("depth") if result else None
        known = depth in decision_record.PIPELINES
        pipeline = depth if known else dd.pipeline_of(built)
        config = result.get("config") if known else None
        config = config if isinstance(config, str) and config else built
        attempt = Path(run_dir).name
        repeat = dd.is_repeat(
            row,
            _classified_by_ask(state),
            _all_decided(state),
            attempt,
            pipeline=pipeline,
            config=config,
        )
        # who asked is read from the session and Orca, never from the row's stored Dispatch
        proof = decide_worker.Proof()
        if not closed and row.get("kind") in ("dispatch", "marker"):
            proof = decide_worker.prove(row)
        facts = {
            "closed": closed,
            "kind": row.get("kind"),
            "dispatch": proof.dispatch,
            "person_typed": proof.person_typed,
            "released": proof.released,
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
            "status": "timed_out"
            if result is None and timed_out
            else "succeeded"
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
            "pick_option_id": outcome["pick_id"],
        }
        if result and isinstance(result.get("state"), str):
            recorded["state"] = result["state"]
        # built before the line is written: a refused reply must leave no recorded answer route
        reply = delivery = None
        if outcome["route"] == "answer":
            delivery = "reply" if row.get("kind") == "dispatch" else "type"
        if delivery == "reply":
            reply = dd.reply_text(
                "decide",
                pick=label,
                confidence=outcome["confidence"],
                rationale=rationale,
            )
        status = "dry_run"
        # a folder routed before the ask closed keeps its line: a second one would only conflict
        held = closed and any(
            line.get("attempt") == attempt for line in state.decided.get(ask_id, [])
        )
        if not dry_run and held:
            status = "applied"
        elif not dry_run and result is None and not timed_out:
            # no result yet: a "failed" line would take the event id the real result needs
            status = "not_ready"
        elif not dry_run:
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
        return {
            "status": status,
            "route": outcome["route"],
            "reason": outcome["reason"],
            "would_route": outcome["would_route"],
            "would_reason": outcome["would_reason"],
            "matched": outcome["matched"],
            "pick": label,
            "confidence": outcome["confidence"],
            "delivery": delivery,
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
    request_mismatch, record_changed (the folder no longer gives the recorded answer), screen_row
    (a screen question is answered by ``type-answer``), ask_closed, not_dispatch, person_typed, or
    a token of the reply text (no_source, no_fact, not_answered, confidence_not_high, no_pick).
    """

    def run() -> dict:
        state = _load()
        row = state.row(ask_id)
        if row is None:
            raise _Stop(2, "unmatched")
        try:
            if kind == "decide":
                if row.get("kind") == "marker":
                    raise _Stop(2, "screen_row")
                if row.get("status") != "open":
                    raise _Stop(2, "ask_closed")
                parts = _decide_parts(state, ask_id, run_dir)
                _proof_or_stop(row)  # still a worker, and nobody typed meanwhile
                text = dd.reply_text("decide", **parts)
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


# ------------------------------------------------------------------------------ type-answer


def _proof_or_stop(row: dict) -> decide_worker.Proof:
    proof = decide_worker.prove(row)
    if not proof.dispatch:
        raise _Stop(2, "not_dispatch", proof.why)
    if proof.person_typed:
        raise _Stop(2, "person_typed")
    return proof


def _read_screen(handle: str) -> dict | None:
    """``result.terminal`` of a screen read, None when it cannot be read."""
    try:
        code, out = type_runner(
            ["terminal", "read", "--terminal", handle, "--screen", "--json"]
        )
        reply = json.loads(out) if code == 0 else None
    except (OSError, ValueError, RecursionError, subprocess.SubprocessError):
        return None
    result = reply.get("result") if isinstance(reply, dict) else None
    terminal = result.get("terminal") if isinstance(result, dict) else None
    return terminal if isinstance(terminal, dict) else None


def _send_line(handle: str, line: str) -> bool:
    """Type ``line`` and Enter into the terminal; True when Orca reports success."""
    try:
        code, _ = type_runner(
            ["terminal", "send", "--terminal", handle, "--text", line, "--enter"]
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return code == 0


@decide_group.command("type-answer")
@click.argument("ask_id")
@click.option(
    "--run-dir",
    "run_dir",
    required=True,
    type=click.Path(path_type=Path),
    help="The run folder whose recorded route is answer.",
)
def type_answer_command(ask_id: str, run_dir: Path) -> None:
    """Type the recorded Decide answer of a screen question into the worker's terminal, once.

    Then run ``delivered --read-back``. Exit 2 (nothing typed): unmatched, not_screen_row,
    ask_closed, not_routed_answer, no_request, request_mismatch, record_changed, already_typed,
    not_dispatch, person_typed, no_terminal, session_moved, moved_on (the worker went on after it
    asked) and not_idle (the screen does not show an empty, idle prompt). Exit 3 send_failed: the
    line may or may not have arrived, and it is never typed again.
    """

    def run() -> dict:
        state = _load()
        row = state.row(ask_id)
        if row is None:
            raise _Stop(2, "unmatched")
        if row.get("kind") != "marker":
            raise _Stop(2, "not_screen_row")
        if row.get("status") != "open":
            raise _Stop(2, "ask_closed")
        parts = _decide_parts(state, ask_id, run_dir)
        folder = Path(run_dir)
        if any(os.path.lexists(folder / n) for n in (TYPED_FILE, DELIVERED_FILE)):
            raise _Stop(2, "already_typed")
        proof = _proof_or_stop(row)
        if proof.released:
            raise _Stop(2, "no_terminal")
        if decide_worker.session_moved(proof.transcript):
            raise _Stop(2, "session_moved")
        records = decide_worker.read_records(proof.transcript)
        if decide_worker.moved_on(records, ask_id):
            raise _Stop(2, "moved_on")
        try:
            line = dd.typed_line(
                str(row.get("code")), str(row.get("question") or ""), **parts
            )
        except dd.ReplyRefused as refusal:
            raise _Stop(2, refusal.reason) from refusal
        # the last check: nothing runs between this read and the send but the note
        screen = _read_screen(proof.terminal)
        if screen is None or not decide_worker.idle_prompt(screen):
            raise _Stop(2, "not_idle")
        note = {
            "schema": TYPED_SCHEMA,
            "ask_id": ask_id,
            "attempt": folder.name,
            "line": line,
            "at": iso_utc(utc_now()),
        }
        try:  # written first, so a send that fails or is cut off is never repeated
            fd = os.open(folder / TYPED_FILE, _FILE_FLAGS, 0o644)
        except FileExistsError as exc:
            raise _Stop(2, "already_typed") from exc
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(note, handle)
        if not _send_line(proof.terminal, line):
            raise _Stop(3, "send_failed")
        return {"status": "typed", "ask_id": ask_id, "line": line}

    _finish(run)


# ------------------------------------------------------------------------------ delivered


def _read_back(row: dict, run_dir: Path) -> str:
    """``readback:<record id>`` of the typed line in the worker's own saved conversation."""
    typed = _read_json(Path(run_dir) / TYPED_FILE)
    if isinstance(typed, dict) and typed.get("ask_id") == row.get("ask_id"):
        proof = decide_worker.prove(row)
        line = typed.get("line")
        if proof.transcript and isinstance(line, str):
            records = decide_worker.read_records(proof.transcript)
            found = decide_worker.typed_record(records, line, typed.get("at"))
            if found:
                return f"readback:{found}"
    raise _Stop(2, "not_read_back")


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
    default=None,
    help="The id of the worker message that the reply answered (a Dispatch ask).",
)
@click.option(
    "--read-back",
    "read_back",
    is_flag=True,
    help="Find the typed line in the worker's saved conversation (a screen question).",
)
def delivered_command(
    ask_id: str, run_dir: Path, message_id: str | None, read_back: bool
) -> None:
    """Record that the recorded Decide answer for ASK_ID was sent to the worker.

    Give exactly one of ``--message-id`` and ``--read-back``. With ``--message-id``, run it only
    after the send succeeded (``orca orchestration reply`` exited 0). With ``--read-back`` it
    records only a line that the worker's session shows it received. It writes
    ``delivered.json`` in the run folder (a temporary file renamed into place, so an interrupted
    write leaves no half note: a missing, empty or cut note is simply written again); the same call
    again adds nothing. ``sent`` lists an
    answer as sent only when this note exists. Exit 2 (nothing written): unmatched, no_request,
    request_mismatch, not_routed_answer (no recorded route ``answer`` for this run), bad_flags,
    bad_message_id (also ``--message-id`` for a screen question), not_screen_row (``--read-back``
    for another kind), not_read_back and delivered_conflict (a note of another ask or attempt is in
    the way).
    """

    def run() -> dict:
        state = _load()
        row = state.row(ask_id)
        if row is None:
            raise _Stop(2, "unmatched")
        _request_of(ask_id, run_dir)
        attempt = Path(run_dir).name
        lines = [
            e for e in state.decided.get(ask_id, []) if e.get("attempt") == attempt
        ]
        if not lines or lines[-1].get("route") != "answer":
            raise _Stop(2, "not_routed_answer")
        if (message_id is None) != read_back:
            raise _Stop(2, "bad_flags", "give one of --message-id and --read-back")
        screen = row.get("kind") == "marker"
        if read_back:
            if not screen:
                raise _Stop(2, "not_screen_row")
            message = _read_back(row, run_dir)
        else:
            message = message_id.strip()
            if screen or not message or len(message) > MAX_MESSAGE_ID_CHARS:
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
    todo = (
        "Check the worker's terminal, type nothing again, and ask the person."
        if row.get("kind") == "marker"
        else "Send it or relay the question, then record the send with "
        "`superclaude asks decide delivered`."
    )
    return (
        f'Decide answered {row.get("code")} ({question}) with "{line.get("pick")}" on {date}, '
        f"but no send is recorded, so the worker may still be waiting. {todo}"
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


# --------------------------------------------------------------------------------- shadow


def _asked(state: _State, ask_id: str) -> tuple[dict, str]:
    """The ledger row of the ask and its category; refused when either is missing."""
    row = state.row(ask_id)
    if row is None:
        raise _Stop(2, "unmatched")
    category = (state.classified.get(ask_id) or {}).get("category")
    if decision_shadow.pair_of(category) is None:
        raise _Stop(2, "no_category")
    return row, category


def _option_ids(state: _State, ask_id: str) -> list[str]:
    """``o1``, ``o2``, ... as ``build`` numbers the options of the ask."""
    fields = (state.classified.get(ask_id) or {}).get("fields") or {}
    options = [o for o in fields.get("options") or [] if isinstance(o, dict)]
    return [f"o{i}" for i in range(1, len(options) + 1)]


@decide_group.command("shadow-status")
def shadow_status_command() -> None:
    """Print ``on`` or ``off``: whether the trial beside the person runs.

    ``off`` when SUPERCLAUDE_DECIDE_SHADOW is ``off`` or ``0``, else the shipped default.
    """
    click.echo("on" if decision_shadow.enabled(os.environ) else "off")


@decide_group.command("shadow-pair")
@click.argument("ask_id")
def shadow_pair_command(ask_id: str) -> None:
    """Print the class of ASK_ID and the two depths that run beside the person.

    Only the class ``owner-only`` has an empty pair. Exit 2: unmatched, no_category.
    """

    def run() -> dict:
        _, category = _asked(_load(), ask_id)
        return {
            "status": "built",
            "ask_id": ask_id,
            **decision_shadow.pair_of(category),
        }

    _finish(run)


@decide_group.command("shadow-map")
@click.argument("ask_id")
@click.option(
    "--option",
    "option_id",
    required=True,
    help="The option the person's chat words mean: o1, o2, ... or other.",
)
def shadow_map_command(ask_id: str, option_id: str) -> None:
    """Record which option of ASK_ID the person's words mean, as one ``human_option`` line.

    The same call again adds nothing. Exit 2 (refused): unmatched, no_category, bad_option,
    event_conflict (another option is already recorded).
    """

    def run() -> dict:
        state = _load()
        _asked(state, ask_id)
        if option_id != "other" and option_id not in _option_ids(state, ask_id):
            raise _Stop(2, "bad_option")
        source = decision_store.coordinator_checkout(
            decision_store.default_git_runner, Path.cwd()
        )
        if isinstance(source, Failure):
            raise _Stop(3, source.reason)
        event = {
            "event": "human_option",
            "event_id": f"human_option:{ask_id}",
            "ask_id": ask_id,
            "at": iso_utc(utc_now()),
            "option": option_id,
        }
        result = decision_store.append(source.source_path, event, by="decide:shadow")
        if not result.ok:
            raise _stop_for(result)
        status = "applied" if result.status == "appended" else "duplicate"
        return {"status": status, "ask_id": ask_id, "option": option_id}

    _finish(run)


def _built(out_root: Path, ask_id: str) -> set[str]:
    """The pipelines that have a run folder for the ask under ``out_root``."""
    found = set()
    for folder in sorted(out_root.glob("*")):
        request = _read_json(folder / "request.json")
        if not isinstance(request, dict):
            continue
        origin = request.get("origin")
        if isinstance(origin, dict) and origin.get("ask_id") == ask_id:
            found.add(dd.pipeline_of(request.get("config")))
    return found


def _listed_checkout(worktree: Path) -> Path:
    """The absolute path of a checkout git lists, with no symbolic link anywhere on it."""
    path = Path(os.path.abspath(worktree))
    if any(part.is_symlink() for part in (path, *path.parents)):
        raise _Stop(2, "symlink")
    listed = decision_store.registered_sources(
        decision_store.default_git_runner, Path.cwd()
    )
    if isinstance(listed, Failure):
        raise _Stop(3, listed.reason)
    if not (_checkout_exists(path) and any(s.root == path for s in listed)):
        raise _Stop(2, "unknown_worktree")
    return path


def _append_result(worktree: Path, login: str, line: dict) -> tuple[Path, bool]:
    """Append ``line`` to the checkout's results file, once for each ask hash."""
    folder = worktree / ".dev" / "decide" / "shadow" / login
    path = folder / decision_shadow.results_name(worktree.name)
    if any(part.is_symlink() for part in (path, *path.parents)):
        raise _Stop(2, "symlink")
    folder.mkdir(parents=True, exist_ok=True)
    flags = os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_NOFOLLOW | os.O_CLOEXEC
    import fcntl  # not at module level: the command line must import off Linux

    with os.fdopen(os.open(path, flags, 0o644), "r+", encoding="utf-8") as handle:
        # released by the close: the read and the append are one step for one ask hash
        fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        held = handle.read()
        for text in held.splitlines():
            try:
                if json.loads(text).get("ask_hash") == line["ask_hash"]:
                    return path, False
            except (ValueError, RecursionError, AttributeError):
                continue
        lead = "\n" if held and not held.endswith("\n") else ""
        handle.write(lead + json.dumps(line, separators=(",", ":")) + "\n")
    return path, True


@decide_group.command("shadow-record")
@click.argument("ask_id")
@click.option(
    "--worktree",
    required=True,
    type=click.Path(path_type=Path),
    help="The worker's checkout: the results line is written into it.",
)
@click.option("--login", required=True, help="The owner of that checkout.")
@click.option(
    "--give-up",
    is_flag=True,
    help="Write a depth of the pair that was never built as failed, not_built.",
)
@click.option(
    "--out-root",
    type=click.Path(path_type=Path),
    default=None,
    help="The folder that holds the run folders, when `build` was given one.",
)
def shadow_record_command(
    ask_id: str, worktree: Path, login: str, give_up: bool, out_root: Path | None
) -> None:
    """Write one results line for the answered ASK_ID INTO THE WORKER'S CHECKOUT.

    This is a write into another checkout than the coordinator's:
    ``<worktree>/.dev/decide/shadow/<login>/<issue>-<worktree>.jsonl``. The line holds hashes,
    option ids, states and counts, never the words of the question. A second call for the same
    ask writes nothing. Exit 2 (nothing written): unmatched, no_category, not_answered,
    bad_login, unknown_worktree, symlink, runs_pending (a depth of the pair has no result line
    yet; route it, with --timed-out if it gave no result, or use --give-up for one never built).
    """

    def run() -> dict:
        state = _load()
        row, category = _asked(state, ask_id)
        if row.get("status") != "answered":
            raise _Stop(2, "not_answered")
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", login):
            raise _Stop(2, "bad_login")
        checkout = _listed_checkout(worktree)
        pair = decision_shadow.pair_of(category)["pair"]
        lines = [e for e in state.decided.get(ask_id, []) if e.get("pipeline") in pair]
        lines.sort(key=lambda e: pair.index(e["pipeline"]))  # in the order of the pair
        root = out_root if out_root is not None else state.root / DEFAULT_OUT_ROOT
        built = _built(Path(root), ask_id) & set(pair)
        runs, reason = [decision_shadow.run_of(e) for e in lines], None
        if not pair:
            reason = "owner_only"
        elif not lines and not built:  # nothing was ever run: say why
            opened = {**row, "status": "open"}
            refused = dd.build_refusal(opened, state.classified.get(ask_id), [])
            reason = refused or "answered_before_build"
        else:
            missing = decision_shadow.pending(pair, lines)
            if missing and (not give_up or built & set(missing)):
                raise _Stop(2, "runs_pending", ", ".join(missing))
            runs += [decision_shadow.not_built(p) for p in missing]
        resolved = next((r for r in state.ledger.resolved if r.ask_id == ask_id), None)
        options = row.get("options") or []
        line = decision_shadow.result_line(
            ask_id=ask_id,
            question=str(row.get("question") or ""),
            options=options,
            category=category,
            asked_at=row.get("asked_at"),
            answered_at=resolved.evidence_at if resolved else None,
            human_s=resolved.seconds if resolved else None,
            human=state.human.get(ask_id),
            runs=runs,
            reason=reason,
        )
        path, written = _append_result(checkout, login, line)
        return {
            "status": "applied" if written else "duplicate",
            "path": str(path),
            "line": line,
        }

    _finish(run)
