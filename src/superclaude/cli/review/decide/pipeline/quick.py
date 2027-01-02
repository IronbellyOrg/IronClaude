"""`review decide quick-run`: the quick and direct path of a Decide run (Task 8).

The session makes every model call with the Agent tool; this command dispatches none. It has two
sub-steps around those calls:

- `--prepare --request F` builds one brief per seat per decision, reserves the calls in the call
  ledger and prints them (`agent`, `brief_path`, `output_path`).
- `--finish <seat outputs folder> --request F` grades the replies with the contract's own row
  rules, writes `models.jsonl`, and writes `pack.md` and `result.json`. When the seats of a
  decision disagree it writes `reconcile-needed.json` and exits 3 ("run again after the
  reconciliation calls", not a run state); `--reconciled <folder>` then finishes the run.

Every file is written inside the request's `output_dir`. A symbolic link at a name this
command reads there, or at a folder or top-level file it writes, is refused; a file written into
a subfolder is moved into place, which replaces a link and never follows it.

Exit codes: 0, 20, 21 (the contract's run states), 3 (reconciliation needed), 1 (a missing seat
file or a file that cannot be written), 2 (usage), 22 (schema or panel mismatch).

A call's tokens and time come from the transcript of the agent whose prompt holds the call's
marker line, and its served model from the proxy log's `AGENT` lines that name that agent's id.
Where a source is missing or ambiguous the row says null or `unknown`; nothing is guessed.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import secrets
import sys
from collections import Counter
from collections.abc import Iterator
from datetime import datetime
from pathlib import Path
from typing import Any

from superclaude.cli.engine.clock import utc_stamp
from superclaude.cli.engine.digest import sha256_hex
from superclaude.cli.review.decide import contract
from superclaude.cli.review.decide.pipeline import models
from superclaude.cli.review.decide.pipeline import preflight as pf
from superclaude.cli.review.decide.pipeline import resolve as rs

CALLS_SCHEMA = "decide-quick-calls/1"
CALLS = "quick-calls.json"
RECONCILE = "reconcile-needed.json"
PACK = "pack.md"
BRIEFS, SEATS = "briefs", "seat-outputs"
PACK_HEADER = "quick: unverified recommendation, no evidence checks run"
CAP_REACHED = "cap reached"
NO_ROW = "missing decision id"  # the grader's cause for no row
EXIT_RECONCILE = 3
STAGE, RECONCILE_STAGE = "quick", "reconcile"
SKILL = Path("skills") / "sc-decide-protocol" / "refs"
# Every name this command reads or writes in `output_dir`.
_OWN_NAMES = (
    BRIEFS,
    SEATS,
    "reconciled",
    models.OUTPUTS,
    models.SLICES,
    models.RESERVATIONS,
    models.MODELS,
    ".ledger.lock",
    CALLS,
    RECONCILE,
    PACK,
    "panel-resolution.json",
    "preflight-record.json",
    "result.json",
    contract.RUN_CLOCK,
)
RECONCILE_TASK = (
    "The seats of a panel answered the decision below and their picks differ. Their answers are "
    "listed without names, in no meaningful order. Settle it by the evidence: check the answers "
    "against the sources and name the evidence that decides. Weigh cost, reversibility, strength "
    "of evidence and fit with the premises the request labels as the owner's. Never count "
    "answers, and never give as a reason how many picked an option."
)


_now = utc_stamp


class Refused(Exception):
    """End the command with `code` and one line on standard error."""

    def __init__(self, code: int, message: str) -> None:
        super().__init__(message)
        self.code = code


def _sha256(text: str) -> str:
    return sha256_hex(text.encode("utf-8"))


def _write_json(path: Path, obj: Any) -> None:
    contract.write_atomic(path, json.dumps(obj, indent=2) + "\n")


def refuse_symlinks(*paths: Path) -> None:
    for path in paths:
        if path.is_symlink():
            raise Refused(2, f"refusing to use a symlink: {path}")


def ref_text(name: str) -> str:
    """A skill reference file: the user copy, then the project copy, then the packaged one."""
    for folder in (
        Path.home() / ".claude" / SKILL,
        Path.cwd() / ".claude" / SKILL,
        Path(__file__).resolve().parents[4] / SKILL,
    ):
        if (folder / name).is_file():
            return (folder / name).read_text(encoding="utf-8").rstrip("\n")
    raise Refused(1, f"skill reference file {name} not found")


def _load_request(path: str) -> dict[str, Any]:
    try:
        request = contract.parse_strict(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise Refused(2, f"cannot read request {path}: {exc}") from exc
    problems = contract.validate_request(request)
    if problems:
        code = 22 if contract.wrong_schema(request) else 2
        raise Refused(code, "; ".join(problems))
    config, _ = contract.resolve_config_depth(request)
    quick = rs.is_direct(config) or (
        rs.needs_panel(config) and config not in rs.FULL_PIPELINE
    )
    if not quick:
        raise Refused(2, f"configuration {config!r} is not run by quick-run")
    return request


def _run_dir(request: dict[str, Any]) -> Path:
    out = Path(request["output_dir"])
    refuse_symlinks(*(out / name for name in _OWN_NAMES))
    out.mkdir(parents=True, exist_ok=True)
    return out


# ------------------------------------------------------------------------- prepare


def _seats(request: dict[str, Any], config: str, out: Path) -> list[dict[str, Any]]:
    """The seats of the run, anchor first: `{slot_id, agent, picker_id, requested_model}`."""
    if rs.is_direct(config):
        wanted = [("quick", rs.DIRECT_SEATS[config], None)]
    else:
        path = out / "panel-resolution.json"
        if path.is_file():
            resolution = json.loads(path.read_text(encoding="utf-8"))
        else:
            try:
                resolution, _ = rs.resolve_panel(config, run_id=request["run_id"])
            except Exception as exc:  # the engine raises several kinds
                raise Refused(22, f"the panel could not be resolved: {exc}") from exc
            rs.write_resolution(out, resolution)
        reviewers = sorted(
            resolution.get("reviewers", []), key=lambda r: r.get("slot_id") != "quick"
        )
        wanted = [
            (r["slot_id"], rs.seat_agent(r["model"]), r["model"]) for r in reviewers
        ]
    if not wanted:
        raise Refused(22, "the panel has no reviewer")
    seats = []
    for slot, agent, model in wanted:
        plan = pf.smoke_plan([(agent, model)], pf.default_agent_dirs())
        if not plan:
            raise Refused(1, f"seat file {agent}.md is not installed or names no model")
        picker = plan[0]["picker_id"]
        seats.append(
            {
                "slot_id": slot,
                "agent": agent,
                "picker_id": picker,
                "requested_model": plan[0]["requested_model"] or picker,
            }
        )
    return seats


def _task_text(request: dict[str, Any], decision: dict[str, Any]) -> str:
    """The `v0` prompt word for word, then the request with this one decision. The run folder
    is left out: it holds the other seats' answers, and every seat answers sealed."""
    hidden = ("output_dir", "preflight_ref", "call_cap", "max_parallel")
    one = {k: v for k, v in request.items() if k not in hidden}
    one["decisions"] = [decision]
    return f"{ref_text('v0-prompt.md')}\n{json.dumps(one, indent=2)}\n"


def _brief(marker: str, task: str) -> str:
    return f"{marker}\n\n{ref_text('roles/decider.md')}\n\n{task}"


def _reserve(
    out: Path,
    request: dict[str, Any],
    seat: dict[str, Any],
    decision_id: str,
    brief: str,
    stage: str,
    cap: int,
) -> str:
    config, depth = contract.resolve_config_depth(request)
    resolution = out / "panel-resolution.json"
    panel = (
        {}
        if rs.is_direct(config)
        else models.slot_info(str(resolution), seat["slot_id"])
    )
    record = models.reserve(
        out,
        run_id=request["run_id"],
        config=config,
        depth=depth,
        stage=stage,
        panel_role=seat["slot_id"],
        card_ids=[decision_id],
        input_digest=_sha256(brief),
        requested_model=seat["requested_model"],
        picker_id=seat["picker_id"],
        agent=seat["agent"],
        call_cap=cap,
        panel=panel,
    )
    return record["attempt_id"]


def _start_seat_clock(out: Path) -> None:
    """Add `first_call_reserved` to the clock `intake` started; without a clock, do nothing."""
    path = out / contract.RUN_CLOCK
    try:
        clock = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return
    if isinstance(clock, dict) and "first_call_reserved" not in clock:
        clock["first_call_reserved"] = _now()
        _write_json(path, clock)


def prepare(request: dict[str, Any]) -> dict[str, Any]:
    out = _run_dir(request)
    for name in (CALLS, "result.json"):
        if (out / name).exists():
            raise Refused(2, f"this run folder already has {name}: {out / name}")
    config, depth = contract.resolve_config_depth(request)
    decisions = request["decisions"]
    state: dict[str, Any] = {
        "schema": CALLS_SCHEMA,
        "run_id": request["run_id"],
        "request_sha256": _sha256(json.dumps(request, sort_keys=True)),
        "started_at": _now(),
        "cap": request.get("call_cap", 1),
        "seats": [],
        "blocked": {},
        "calls": [],
        "reconcile": [],
    }
    if decisions:
        seats = state["seats"] = _seats(request, config, out)
        planned = len(decisions) * (len(seats) + (1 if len(seats) > 1 else 0))
        cap = state["cap"] = request.get("call_cap") or math.ceil(1.5 * planned)
        token = secrets.token_hex(8)
        (out / BRIEFS).mkdir(exist_ok=True)
        (out / SEATS).mkdir(exist_ok=True)
        for index, decision in enumerate(decisions):
            # A decision gets all its seat calls or none: a half panel is never dispatched.
            if models.counts(out)["calls"] + len(seats) > cap:
                state["blocked"][decision["id"]] = CAP_REACHED
                continue
            task = _task_text(request, decision)
            for seat in seats:
                marker = (
                    f"[decide-call {token} {index} {seat['slot_id']} {seat['agent']}]"
                )
                brief = _brief(marker, task)
                attempt = _reserve(
                    out, request, seat, decision["id"], brief, STAGE, cap
                )
                _start_seat_clock(out)
                brief_path = out / BRIEFS / f"{attempt}.md"
                contract.write_atomic(brief_path, brief)
                state["calls"].append(
                    {
                        "attempt_id": attempt,
                        "index": index,
                        "slot_id": seat["slot_id"],
                        "agent": seat["agent"],
                        "marker": marker,
                        "brief_path": str(brief_path),
                        "output_path": str(out / SEATS / f"{attempt}.json"),
                    }
                )
        state["token"] = token
    _write_json(out / CALLS, state)
    return state


# ------------------------------------------------------------- what a call cost


def _stamp(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def _transcripts(name: str) -> Iterator[Path]:
    base = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    return base.glob(f"projects/*/*/subagents/{name}")


def _jsonl(path: Path) -> list[dict[str, Any]]:
    text = path.read_text(encoding="utf-8", errors="replace")
    return [json.loads(ln) for ln in text.splitlines() if ln]


def _transcript_heads() -> list[tuple[Path, str]]:
    """Each agent transcript with the prompt its first line holds."""
    found = []
    for path in _transcripts("agent-*.jsonl"):
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                first = json.loads(fh.readline())
            content = first["message"]["content"]
            if not isinstance(content, str):
                content = "".join(b.get("text", "") for b in content)
            found.append((path, content))
        except (OSError, ValueError, KeyError, TypeError, AttributeError):
            continue
    return found


def _transcript(
    marker: str, heads: list[tuple[Path, str]]
) -> tuple[str, list[dict[str, Any]]] | None:
    """The agent id and lines of the one agent transcript whose prompt holds `marker`, else
    None. The id is the one in the file name `agent-<id>.jsonl`."""
    found = []
    for path, content in heads:
        if marker in content:
            try:
                found.append((path.stem.removeprefix("agent-"), _jsonl(path)))
            except (OSError, ValueError):
                continue
    return found[0] if len(found) == 1 else None


def _named_transcript(agent_id: str) -> list[dict[str, Any]]:
    """The lines of the one transcript of this agent; empty when there is none to trust."""
    found = list(_transcripts(f"agent-{agent_id}.jsonl"))
    try:
        return _jsonl(found[0]) if len(found) == 1 else []
    except (OSError, ValueError):
        return []


def _log_lines() -> list[str]:
    """The lines of the proxy log, its rotated copy first."""
    named = os.environ.get("GW_PROXY_LOGFILE")
    cache = os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache"
    log = Path(named) if named else Path(cache) / "ccsession" / "proxy.log"
    lines = []
    for path in (log.with_name(log.name + ".1"), log):
        if path.is_file():
            lines += path.read_text(encoding="utf-8", errors="replace").splitlines()
    return lines


def _proxy_slice(agent_id: str, lines: list[str]) -> str | None:
    """The log lines that name this agent."""
    mark = f" agent={agent_id} "
    return "".join(ln + "\n" for ln in lines if mark in ln) or None


def measure_agent(
    agent_id: str,
    picker_id: str,
    requested_model: str,
    lines: list[dict[str, Any]] | None = None,
    log_lines: list[str] | None = None,
) -> dict[str, Any]:
    """The `models.finish` fields of one agent's call: the served model and log slice from the
    proxy log, and tokens and `wall_s` from its transcript when there is one."""
    models.check_agent_id(agent_id)
    log = _proxy_slice(agent_id, _log_lines() if log_lines is None else log_lines)
    evidence = models.served(log or "", agent_id, requested_model, picker_id)
    out: dict[str, Any] = {"call_evidence": evidence}
    if log is not None:
        out["log_slice"] = log
    if lines is None:
        lines = _named_transcript(agent_id)
    usage: dict[str, dict[str, Any]] = {}
    stamps = []
    for line in lines:
        if line.get("timestamp"):
            stamps.append(_stamp(line["timestamp"]))
        message = line.get("message")
        if line.get("type") == "assistant" and isinstance(message, dict):
            if message.get("usage"):
                usage[message.get("id")] = message["usage"]  # one entry per reply
    if usage:
        names = {
            "tokens_in": "input_tokens",
            "tokens_cache_read": "cache_read_input_tokens",
            "tokens_cache_write": "cache_creation_input_tokens",
            "tokens_out": "output_tokens",
        }
        out["tokens"] = {
            ours: sum(u.get(theirs) or 0 for u in usage.values())
            for ours, theirs in names.items()
        }
    if stamps:
        out["wall_s"] = round((max(stamps) - min(stamps)).total_seconds(), 3)
    return out


def measure(
    marker: str, picker_id: str, requested_model: str, cache: dict[str, Any]
) -> dict[str, Any]:
    """`measure_agent` for the call whose brief holds `marker`; nothing without its transcript,
    because the quick path learns the agent id from the file name."""
    if not cache:  # one reading serves every call of one `--finish`
        cache.update(heads=_transcript_heads(), log=_log_lines())
    found = _transcript(marker, cache["heads"])
    if found is None:
        return {}
    agent_id, lines = found
    return measure_agent(agent_id, picker_id, requested_model, lines, cache["log"])


# -------------------------------------------------------------------------- finish


def _stray(row: Any, decision_id: str) -> Any:
    """A row of a reply that answers another id, renamed so that it matches no decision and the
    contract's grader reports it as an extra."""
    rid = row.get("id") if isinstance(row, dict) else None
    if not (isinstance(rid, str) and rid):
        return row
    return {"id": f"{rid} (in the reply for {decision_id})"}


def _split_reply(
    raw: bytes | None, decision_id: str
) -> tuple[list[Any] | None, list[Any]]:
    """`(rows for this decision, other rows)`; the first is None when there is no readable reply."""
    if raw is None:
        return None, []
    try:
        rows = contract.rows_of_reply(contract.parse_strict(raw.decode("utf-8")))
    except ValueError:
        return None, []
    if rows is None:
        return None, []
    mine = [r for r in rows if isinstance(r, dict) and r.get("id") == decision_id]
    return mine, [_stray(r, decision_id) for r in rows if r not in mine]


def _close_call(
    out: Path,
    call: dict[str, Any],
    seat: dict[str, Any],
    reply: Path,
    decision: dict[str, Any],
    cache: dict[str, Any],
) -> tuple[list[Any] | None, list[Any]]:
    """Write the call's ledger row (once) and return its split reply (`_split_reply`).

    A call that already has a row is read back from the published copy, so a second `--finish`
    grades the same bytes as the first."""
    done = {r["attempt_id"]: r for r in models.rows(out)}
    row = done.get(call["attempt_id"])
    if row is not None:
        stored = row.get("output")
        if stored:
            refuse_symlinks(Path(stored).parent, Path(stored))
        raw = Path(stored).read_bytes() if stored else None
        return _split_reply(raw, decision["id"])
    refuse_symlinks(reply.parent, reply)
    raw = reply.read_bytes() if reply.is_file() else None
    mine, others = _split_reply(raw, decision["id"])
    ok = contract.grade_one(decision, mine)["status"] == "ok"
    models.finish(
        out,
        call["attempt_id"],
        outcome="ok" if ok else "failed",
        output=raw,
        **measure(call["marker"], seat["picker_id"], seat["requested_model"], cache),
    )
    return mine, others


def _picks_agree(graded: list[dict[str, Any]], decision: dict[str, Any]) -> bool:
    key = "pick_option_id" if decision.get("options") else "pick_text"
    return len({row[key] for row in graded}) == 1


def _reconcile_brief(marker: str, task: str, answers: list[dict[str, Any]]) -> str:
    keys = ("pick_option_id", "pick_text", "confidence_level", "rationale")
    listed = sorted(
        json.dumps({k: a[k] for k in keys if k in a}, sort_keys=True) for a in answers
    )
    return _brief(
        marker,
        f"{RECONCILE_TASK}\n\nAnswers:\n" + "\n".join(listed) + f"\n\n{task}",
    )


def _panel_seconds(out: Path) -> dict[str, Any]:
    try:
        clock = json.loads((out / contract.RUN_CLOCK).read_text(encoding="utf-8"))
        begun = datetime.strptime(clock["intake_start"], contract.UTC_FORMAT)
    except (OSError, ValueError, KeyError, TypeError):
        return {"panel_s": None, "panel_s_reason": "no run clock"}
    if "first_call_reserved" not in clock:
        return {"panel_s": None, "panel_s_reason": "no seat call was reserved"}
    first = datetime.strptime(clock["first_call_reserved"], contract.UTC_FORMAT)
    return {"panel_s": max(0, int((first - begun).total_seconds()))}


def _result_extras(
    out: Path, config: str, seats: list[dict[str, Any]]
) -> dict[str, Any]:
    ledger = models.rows(out)
    extra: dict[str, Any] = {
        "verified": False,
        "checks_run": [],
        "invalid_calls": models.invalid_calls(ledger),
        "preflight_calls": 0,
        "panel_resolution_path": None,
        "timings": _panel_seconds(out),
    }
    record = out / "preflight-record.json"
    if record.is_file():
        extra["preflight_calls"] = json.loads(record.read_text(encoding="utf-8"))[
            "preflight_calls"
        ]
    resolution = out / "panel-resolution.json"
    if not rs.is_direct(config) and resolution.is_file():
        extra["panel_resolution_path"] = str(resolution)
        data = json.loads(resolution.read_text(encoding="utf-8"))
        served: dict[str, dict[str, Any]] = {}
        for r in ledger:  # a seat with any call not proven served keeps that one
            if served.get(r["panel_role"], {}).get("status", "served") == "served":
                served[r["panel_role"]] = r["call_evidence"]
        extra["panel"] = {
            k: data.get(k)
            for k in ("template_id", "template_sha256", "tiers_sha256", "environment")
        }
        # quick-run and preflight resolve with these and hard-exclude no class
        extra["panel"]["flags"] = {
            "env": rs.ENV,
            "strict_distinct": rs.STRICT_DISTINCT,
            "kind": rs.KIND,
            "hard_exclude_class": [],
        }
        extra["panel"]["seats"] = [
            {
                "slot_id": s["slot_id"],
                "role": s["slot_id"],
                "requested_model": s["requested_model"],
                "seat_agent": s["agent"],
                "served_model": served.get(s["slot_id"], {}).get("served_model"),
                "status": served.get(s["slot_id"], {}).get("status", "unknown"),
            }
            for s in seats
        ]
    return extra


def _pack(request: dict[str, Any], graded: list[dict[str, Any]]) -> str:
    lines = [f"# {PACK_HEADER}", ""]
    for decision, row in zip(request["decisions"], graded):
        picked = (row["pick_option_id"], row["pick_text"])
        pick = ": ".join(t for t in picked if t) or "no pick"
        lines += [
            f"## {decision['id']}",
            "",
            decision["question"],
            "",
            f"- Status: {row['status']}",
            f"- Pick: {pick}",
            f"- Why: {row['rationale']}",
            "",
        ]
    return "\n".join(lines)


def finish(request: dict[str, Any], seat_outputs: Path, reconciled: Path | None) -> int:
    out = _run_dir(request)
    try:
        state = json.loads((out / CALLS).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise Refused(2, f"run --prepare first: {exc}") from exc
    if state.get("request_sha256") != _sha256(json.dumps(request, sort_keys=True)):
        raise Refused(2, "the request differs from the one --prepare read")
    if (out / "result.json").exists():
        raise Refused(2, f"result file already exists: {out / 'result.json'}")
    refuse_symlinks(seat_outputs)
    if reconciled is not None:
        refuse_symlinks(reconciled)
        if not state["reconcile"]:
            raise Refused(2, "no reconciliation was asked for")
    elif state["reconcile"]:
        print(f"reconciliation needed: {out / RECONCILE}", file=sys.stderr)
        return EXIT_RECONCILE

    config, _ = contract.resolve_config_depth(request)
    seats = {s["slot_id"]: s for s in state["seats"]}
    blocked: dict[str, str] = dict(state["blocked"])
    reply_rows: list[Any] = []
    unreadable: set[str] = set()
    differing: list[tuple[int, list[dict[str, Any]]]] = []
    measured: dict[str, Any] = {}
    for index, decision in enumerate(request["decisions"]):
        if decision["id"] in blocked:
            continue
        answers = [
            _close_call(
                out,
                call,
                seats[call["slot_id"]],
                seat_outputs / f"{call['attempt_id']}.json",
                decision,
                measured,
            )
            for call in state["calls"]
            if call["index"] == index
        ]
        graded = [contract.grade_one(decision, mine) for mine, _ in answers]
        reply_rows += [row for _, others in answers for row in others]
        failed = [a for a, g in zip(answers, graded) if g["status"] != "ok"]
        if failed:
            mine = failed[0][0]
            if mine is None:
                unreadable.add(decision["id"])
            reply_rows += mine or []
        elif _picks_agree(graded, decision):
            reply_rows += answers[0][0]
        else:
            differing.append((index, graded))

    if differing and reconciled is None:
        return _ask_reconciliation(out, request, state, differing, seat_outputs)

    for position, entry in enumerate(state["reconcile"], 1):
        decision = request["decisions"][entry["index"]]
        mine, others = _close_call(
            out,
            entry,
            state["seats"][0],
            reconciled / f"{position}.json",
            decision,
            measured,
        )
        if mine is None:
            unreadable.add(decision["id"])
        reply_rows += (mine or []) + others
    return _write_result(out, request, state, config, reply_rows, blocked, unreadable)


def _ask_reconciliation(
    out: Path,
    request: dict[str, Any],
    state: dict[str, Any],
    differing: list[tuple[int, list[dict[str, Any]]]],
    seat_outputs: Path,
) -> int:
    anchor = state["seats"][0]
    for index, graded in differing:
        decision = request["decisions"][index]
        marker = f"[decide-call {state['token']} {index} {RECONCILE_STAGE}]"
        brief = _reconcile_brief(marker, _task_text(request, decision), graded)
        try:
            attempt = _reserve(
                out,
                request,
                anchor,
                decision["id"],
                brief,
                RECONCILE_STAGE,
                state["cap"],
            )
        except models.CapReached:
            state["blocked"][decision["id"]] = CAP_REACHED
            continue
        state["reconcile"].append(
            {
                "attempt_id": attempt,
                "index": index,
                "marker": marker,
                "brief": brief,
            }
        )
    _write_json(out / CALLS, state)
    if not state["reconcile"]:  # the cap stopped every one: finish now
        return finish(request, seat_outputs, None)
    _write_json(
        out / RECONCILE,
        {
            "decisions": [
                {
                    "id": request["decisions"][e["index"]]["id"],
                    "agent": anchor["agent"],
                    "brief": e["brief"],
                }
                for e in state["reconcile"]
            ]
        },
    )
    print(f"reconciliation needed: {out / RECONCILE}", file=sys.stderr)
    return EXIT_RECONCILE


def _name_unreadable(rows: list[dict[str, Any]], ids: set[str]) -> None:
    """The contract's grader names an unreadable reply only when the whole run has none, so a
    run of several decisions gets the same cause here, row by row."""
    for row in rows:
        if row["id"] in ids and row["rationale"] == NO_ROW:
            row["rationale"] = contract.BAD_REPLY


def _write_result(
    out: Path,
    request: dict[str, Any],
    state: dict[str, Any],
    config: str,
    reply_rows: list[Any],
    blocked: dict[str, str],
    unreadable: set[str],
) -> int:
    ledger_file = out / models.MODELS
    if not ledger_file.exists():
        contract.write_atomic(ledger_file, "")
    pack_path = None
    if request["decisions"]:
        graded, _ = contract.grade_rows(request, reply_rows)
        graded = [
            contract.blocked_row(r["id"], blocked[r["id"]]) if r["id"] in blocked else r
            for r in graded
        ]
        _name_unreadable(graded, unreadable)
        pack_path = out / PACK
        contract.write_atomic(pack_path, _pack(request, graded))
    held = [r for r in models.reservations(out) if r["kind"] == "call"]
    path = out / "result.json"
    code = contract.write_result(
        path,
        request,
        reply_rows,
        ledger_file,
        state["started_at"],
        _now(),
        pack_path=pack_path,
        extra=_result_extras(out, config, state["seats"]),
        blocked=blocked,
        calls={
            "used": len(held),
            "cap": state["cap"],
            "by_stage": dict(Counter(r["stage"] for r in held)),
        },
    )
    if unreadable and path.is_file():
        result = json.loads(path.read_text(encoding="utf-8"))
        _name_unreadable(result["decisions"], unreadable)
        for rid in sorted(unreadable):
            result["reason"] = result["reason"].replace(
                f"{rid}: {NO_ROW}", f"{rid}: {contract.BAD_REPLY}"
            )
            print(f"cause: {rid}: {contract.BAD_REPLY}")
        _write_json(path, result)
    return code


# ----------------------------------------------------------------------- the command


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="superclaude review decide quick-run", allow_abbrev=False
    )
    step = parser.add_mutually_exclusive_group(required=True)
    step.add_argument(
        "--prepare", action="store_true", help="build and reserve the calls"
    )
    step.add_argument(
        "--finish", metavar="FOLDER", help="the folder of the seat replies"
    )
    parser.add_argument("--reconciled", help="the folder of the reconciliation replies")
    parser.add_argument("--request", required=True)
    return parser


def quick_run_main(args: list[str]) -> None:
    """`quick-run --prepare --request F`, or `--finish <folder> [--reconciled <folder>]`."""
    parser = _parser()
    ns = parser.parse_args(args)
    if ns.prepare and ns.reconciled:
        parser.error("--reconciled goes with --finish")
    try:
        request = _load_request(ns.request)
        off = contract.switched_off(request)
        if off:
            print(off, file=sys.stderr)
            sys.exit(contract.EXIT_USAGE)
        if ns.prepare:
            state = prepare(request)
            printed = [
                {k: c[k] for k in ("agent", "brief_path", "output_path")}
                for c in state["calls"]
            ]
            print(
                json.dumps(
                    {
                        "calls": printed,
                        "seat_outputs": str(Path(request["output_dir"]) / SEATS),
                    }
                )
            )
            sys.exit(0)
        sys.exit(
            finish(
                request,
                Path(ns.finish),
                Path(ns.reconciled) if ns.reconciled else None,
            )
        )
    except Refused as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(exc.code)
    except (models.LedgerError, OSError) as exc:
        print(f"quick-run failed: {exc}", file=sys.stderr)
        sys.exit(1)
    except (ValueError, KeyError, TypeError, AttributeError, IndexError) as exc:
        said = " ".join(
            f"{type(exc).__name__}: {exc}".split()
        )  # a saved file or a stamp
        print(f"quick-run failed: {said}", file=sys.stderr)
        sys.exit(1)
