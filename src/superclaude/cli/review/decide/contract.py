"""Request, row and reply validation and result.json writing (CONTRACT layer).

Standard library only. The model reasons; this module checks and writes files
(requirements FR-A-012, FR-A-013, FR-A-015, FR-A-016, FR-A-018; contract sections
2 to 6). Exit codes: 0 READY, 20 PARTIAL, 21 EMPTY, 22 schema or version
mismatch, 2 usage (missing or forbidden key, collision, `config` and `depth` that
disagree), 1 only when `result.json` (or the `run-clock.json` that `intake` starts) cannot
be written. Amendments A1 to A10 of the merged design (source section 4.1) are applied here.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMAS = {
    "request": "decide-request/1",
    "card": "decide-card/1",
    "result": "decide-result/1",
}
# The number a skill passes to `intake --expect-version` (the /N of the schemas).
SCHEMA_VERSION = 1
FORBIDDEN_FIELDS = (
    "recommendation",
    "pick",
    "classification",
    "prior_verdict",
    "answer",
    "owner_answer",
    "human_answer",
)
REQUIRED_KEYS = ("schema", "run_id", "output_dir", "repo", "decisions")

EXIT_READY, EXIT_PARTIAL, EXIT_EMPTY = 0, 20, 21
EXIT_MISMATCH, EXIT_FAILURE, EXIT_USAGE = 22, 1, 2

REPO = "IronbellyOrg/IronClaude"
DEPTHS = ("quick", "standard", "deep")
# Amendment A1 (merged design, source section 4.1): the depth each named configuration
# belongs to. `v0` is not listed: it accepts any depth and echoes it. A name that is not
# listed here (an eval arm's own label) names no depth, so only `depth` decides.
CONFIG_DEPTH = {
    "quick-t3": "quick",
    "quick-t4": "quick",
    "direct-t3": "quick",
    "direct-t4": "quick",
    "quick-worker-tier2": "quick",
    "quick-duo": "quick",
    "quick-trio": "quick",
    "standard": "standard",
    "deep": "deep",
    "deep-opus": "deep",
}
V0 = "v0"
# With no `config`, `depth` picks one of these (amendment A1, rule 4 and 18.1 rule 1).
DEPTH_CONFIG = {"quick": "quick-t3", "standard": "standard", "deep": "deep"}
# Switched off (issue 917): `intake` refuses every name here before any model call. A request
# made by hand may run `v0`, `quick-t3`, `standard` and `deep` (issue 1720): each of the three
# is proven by one real run before it stays out of this list. A request that names neither
# `config` nor `depth` runs `standard`, or `v0` while `standard` is in this list. Building a
# deeper run for a worker's question is a separate switch (`asks/decision_decide.py`,
# `DEPTHS_READY`).
NOT_READY = (
    "quick-t4",
    "direct-t3",
    "direct-t4",
    "quick-worker-tier2",
    "quick-duo",
    "quick-trio",
    "deep-opus",
)
# Configurations whose result has no pack: `v0` and the `v0` prompt run by a Tier 2 worker.
PACKLESS_CONFIGS = (V0, "quick-worker-tier2")
REPLY_ROUTES = ("dispatch-reply", "person-only", "none")
RESULT_EXTRA_KEYS = (
    "verified",
    "checks_run",
    "preflight_calls",
    "panel_resolution_path",
    "invalid_calls",
    "panel",
    "timings",
    # a pipeline run (spec section 11)
    "module_version",
    "min_cli_version",
    "digests",
    "independence",
    "stage_limit",
)
CLASSES = ("DECIDED", "LOCKED", "MOVED", "OPEN")
STATUSES = ("ok", "BLOCKED", "failed")
CONFIDENCE = ("high", "moderate", "low")
MAX_RATIONALE_WORDS = 150
BAD_REPLY = "reply is not one JSON object with a decisions list"
UTC_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_utc(value: Any) -> bool:
    try:
        datetime.strptime(value, UTC_FORMAT)
    except (TypeError, ValueError):
        return False
    return True


def wrong_schema(request: Any) -> bool:
    return (
        isinstance(request, dict)
        and "schema" in request
        and request["schema"] != SCHEMAS["request"]
    )


def validate_request(obj: Any) -> list[str]:
    """Problems with a decide-request/1 object (contract section 2); empty when valid."""
    if not isinstance(obj, dict):
        return ["request is not a JSON object"]
    problems = [f"missing required key: {k}" for k in REQUIRED_KEYS if k not in obj]
    if wrong_schema(obj):
        problems.append(
            f"wrong schema {obj['schema']!r}, expected {SCHEMAS['request']!r}"
        )
    problems += [f"forbidden field: {k}" for k in FORBIDDEN_FIELDS if k in obj]
    if "run_id" in obj and not (isinstance(obj["run_id"], str) and obj["run_id"]):
        problems.append("run_id must be a non-empty string")
    if "output_dir" in obj and not (
        isinstance(obj["output_dir"], str) and os.path.isabs(obj["output_dir"])
    ):
        problems.append("output_dir must be an absolute path")
    if "repo" in obj and obj["repo"] != REPO:
        problems.append(f"repo must be {REPO!r}")
    if "decisions" in obj:
        problems += _decision_problems(obj["decisions"])
    if "depth" in obj and obj["depth"] not in DEPTHS:
        problems.append(f"depth must be one of {', '.join(DEPTHS)}")
    if "config" in obj and not (isinstance(obj["config"], str) and obj["config"]):
        problems.append("config must be a non-empty string")
    if "call_cap" in obj and not (_is_int(obj["call_cap"]) and obj["call_cap"] >= 1):
        problems.append("call_cap must be an integer of at least 1")
    if "max_parallel" in obj:
        mp = obj["max_parallel"]
        counts = list(mp.values()) if isinstance(mp, dict) else [mp]
        if not counts or not all(_is_int(c) and c >= 1 for c in counts):
            problems.append("max_parallel must be a number or object of numbers >= 1")
    if "stage_timeout_s" in obj:
        t = obj["stage_timeout_s"]
        if isinstance(t, bool) or not isinstance(t, (int, float)) or t <= 0:
            problems.append("stage_timeout_s must be a number above 0")
    if "origin" in obj:
        problems += _origin_problems(obj["origin"])
    if "preflight_ref" in obj and not (
        isinstance(obj["preflight_ref"], str) and os.path.isabs(obj["preflight_ref"])
    ):
        problems.append("preflight_ref must be an absolute path")
    problems += _config_depth_problems(obj)
    return problems


def _origin_problems(origin: Any) -> list[str]:
    if not isinstance(origin, dict):
        return ["origin must be an object"]
    route = origin.get("reply_route")
    if "reply_route" in origin and route not in REPLY_ROUTES:
        return [f"origin.reply_route must be one of {', '.join(REPLY_ROUTES)}"]
    return []


def _config_depth_problems(obj: dict[str, Any]) -> list[str]:
    """Amendment A1: `config` and `depth` may both be given only when they agree."""
    config, depth = obj.get("config"), obj.get("depth")
    if (
        isinstance(config, str)
        and config in CONFIG_DEPTH
        and depth in DEPTHS
        and CONFIG_DEPTH[config] != depth
    ):
        return [
            f"config {config!r} belongs to depth {CONFIG_DEPTH[config]!r}, "
            f"but the request says depth {depth!r}"
        ]
    return []


def resolve_config_depth(request: dict[str, Any]) -> tuple[str, str]:
    """The (config, depth) a valid request runs (amendment A1, source section 4.1).

    Only `config`: the depth of that configuration. Only `depth`: the configuration of that
    depth (`quick` is `quick-t3`). Both: they agree (intake refused them otherwise); `v0` and
    an unlisted name take the given depth. Neither: `standard` and `standard`, or `v0` at
    `standard` while `NOT_READY` names `standard`."""
    config, depth = request.get("config"), request.get("depth")
    if config is None:
        if depth is None:
            return (V0 if "standard" in NOT_READY else "standard"), "standard"
        return DEPTH_CONFIG[depth], depth
    if depth is None:
        depth = CONFIG_DEPTH.get(config, "standard")
    return config, depth


def switched_off(request: Any) -> str | None:
    """Why a valid request may not run (``NOT_READY``), else None.

    ``intake`` and the two later commands that lead to a call ask this; an invalid request is
    theirs to report."""
    if validate_request(request):
        return None
    config, _ = resolve_config_depth(request)
    if config not in NOT_READY:
        return None
    runs = ", ".join([V0, *(c for c in CONFIG_DEPTH if c not in NOT_READY)])
    return f"configuration {config} is switched off; these run: {runs}"


def _decision_problems(decisions: Any) -> list[str]:
    if not isinstance(decisions, list):
        return ["decisions must be a list"]
    problems: list[str] = []
    seen: set[str] = set()
    for i, d in enumerate(decisions):
        where = f"decisions[{i}]"
        if not isinstance(d, dict):
            problems.append(f"{where} is not an object")
            continue
        problems += [
            f"forbidden field in {where}: {k}" for k in FORBIDDEN_FIELDS if k in d
        ]
        if not (isinstance(d.get("id"), str) and d["id"]):
            problems.append(f"{where}: id must be a non-empty string")
        elif d["id"] in seen:
            problems.append(f"{where}: duplicate id {d['id']}")
        else:
            seen.add(d["id"])
        if not isinstance(d.get("question"), str):
            problems.append(f"{where}: question must be a string")
        problems += _option_problems(where, d.get("options"))
    return problems


def _option_problems(where: str, options: Any) -> list[str]:
    if options is None:
        return []
    if not isinstance(options, list):
        return [f"{where}: options must be a list"]
    problems: list[str] = []
    seen: set[str] = set()
    for j, o in enumerate(options):
        if not (isinstance(o, dict) and isinstance(o.get("id"), str) and o["id"]):
            problems.append(f"{where}: options[{j}] needs a string id")
        elif o["id"] in seen:
            problems.append(f"{where}: duplicate option id {o['id']}")
        else:
            seen.add(o["id"])
        if isinstance(o, dict) and not isinstance(o.get("text"), str):
            problems.append(f"{where}: options[{j}] needs a string text")
    return problems


def validate_row(obj: Any) -> list[str]:
    """Problems with one decisions[] row (contract section 5) as the model writes it."""
    if not isinstance(obj, dict):
        return ["row is not a JSON object"]
    problems = []
    if not (isinstance(obj.get("id"), str) and obj["id"]):
        problems.append("id must be a non-empty string")
    problems += [
        f"missing key: {k}"
        for k in ("pick_option_id", "pick_text", "rationale")
        if k not in obj
    ]
    pick = obj.get("pick_option_id")
    if pick is not None and not (isinstance(pick, str) and pick):
        problems.append("pick_option_id must be a non-empty string or null")
    if "pick_text" in obj and not isinstance(obj["pick_text"], str):
        problems.append("pick_text must be a string")
    if "rationale" in obj:
        text = obj["rationale"]
        if not isinstance(text, str):
            problems.append("rationale must be a string")
        elif len(text.split()) > MAX_RATIONALE_WORDS:
            problems.append(
                f"rationale over {MAX_RATIONALE_WORDS} words ({len(text.split())})"
            )
    if "confidence_level" in obj and obj["confidence_level"] not in CONFIDENCE:
        problems.append("confidence_level must be high, moderate or low")
    if "class" in obj and obj["class"] not in CLASSES:
        problems.append("class must be DECIDED, LOCKED, MOVED or OPEN")
    if "status" in obj and obj["status"] not in STATUSES:
        problems.append("status must be ok, BLOCKED or failed")
    return problems


def rows_of_reply(reply: Any) -> list[Any] | None:
    ok = isinstance(reply, dict) and isinstance(reply.get("decisions"), list)
    return reply["decisions"] if ok else None


def _failed_row(row_id: str, cause: str) -> dict[str, Any]:
    return {
        "id": row_id,
        "class": "OPEN",
        "status": "failed",
        "pick_option_id": None,
        "pick_text": "",
        "rationale": cause,
    }


def grade_one(decision: dict[str, Any], matches: list[Any] | None) -> dict[str, Any]:
    """One result row for one request decision; nothing is repaired."""
    rid = decision["id"]
    if matches is None:
        return _failed_row(rid, BAD_REPLY)
    if not matches:
        return _failed_row(rid, "missing decision id")
    if len(matches) > 1:
        return _failed_row(rid, "duplicate decision id")
    row = matches[0]
    problems = validate_row(row)
    if problems:
        return _failed_row(rid, "; ".join(problems))
    if row.get("status", "ok") != "ok":
        return _failed_row(rid, "reply row status must be ok or absent")
    option_ids = {o["id"] for o in decision.get("options") or []}
    pick = row["pick_option_id"]
    if pick is None and option_ids:
        return _failed_row(rid, "null pick")
    if pick is not None and pick not in option_ids:
        return _failed_row(rid, "option id not in the request")
    out = {
        "id": rid,
        "class": "OPEN",
        "status": "ok",
        "pick_option_id": pick,
        "pick_text": row["pick_text"],
    }
    if "confidence_level" in row:
        out["confidence_level"] = row["confidence_level"]
    out["rationale"] = row["rationale"]
    return out


def grade_rows(
    request: dict[str, Any], rows: list[Any] | None
) -> tuple[list[dict[str, Any]], list[str]]:
    """Result rows in request order, plus reply rows that match no decision."""
    wanted = {d["id"] for d in request["decisions"]}
    by_id: dict[str, list[Any]] = {}
    extras: list[str] = []
    for i, row in enumerate(rows or []):
        rid = row.get("id") if isinstance(row, dict) else None
        if not (isinstance(rid, str) and rid):
            extras.append(f"reply row {i} has no usable id")
        elif rid not in wanted:
            extras.append(f"extra decision id: {rid}")
        else:
            by_id.setdefault(rid, []).append(row)
    results = [
        grade_one(d, None if rows is None else by_id.get(d["id"], []))
        for d in request["decisions"]
    ]
    return results, extras


def validate_reply(obj: Any, request: dict[str, Any]) -> list[str]:
    """Problems with a parsed model reply against its request; empty when every row is ok."""
    problems = validate_request(request)
    if problems:
        return [f"request: {p}" for p in problems]
    results, extras = grade_rows(request, rows_of_reply(obj))
    failed = [
        f"{r['id']}: {r['rationale']}" for r in results if r["status"] == "failed"
    ]
    return failed + extras


def _timings_problems(timings: Any) -> list[str]:
    """`timings` of a result: `panel_s` (null needs a `panel_s_reason`) and optional `smoke_s`."""
    if not isinstance(timings, dict):
        return ["timings must be an object"]
    problems: list[str] = []

    def is_seconds(value: Any) -> bool:
        return (
            not isinstance(value, bool)
            and isinstance(value, (int, float))
            and value >= 0
        )

    if "panel_s" in timings and not (
        timings["panel_s"] is None or is_seconds(timings["panel_s"])
    ):
        problems.append("timings.panel_s must be a number of seconds or null")
    if "panel_s" in timings and timings["panel_s"] is None:
        reason = timings.get("panel_s_reason")
        if not (isinstance(reason, str) and reason.strip()):
            problems.append(
                "timings.panel_s is null, so timings.panel_s_reason must say why"
            )
    if "panel_s_reason" in timings and not isinstance(timings["panel_s_reason"], str):
        problems.append("timings.panel_s_reason must be a string")
    if "smoke_s" in timings and not (
        timings["smoke_s"] is None or is_seconds(timings["smoke_s"])
    ):
        problems.append("timings.smoke_s must be a number of seconds or null")
    return problems


def validate_result_extras(extra: Any, config: str) -> list[str]:
    """Problems with the optional result fields a pipeline writes (amendment A4); empty when ok.

    `verified` is false for quick and `v0` and may be true only for the full pipeline;
    `checks_run` is empty for quick."""
    if not isinstance(extra, dict):
        return ["result fields must be an object"]
    problems = [
        f"unknown result field: {k}" for k in extra if k not in RESULT_EXTRA_KEYS
    ]
    quick_like = config == V0 or CONFIG_DEPTH.get(config) == "quick"
    if "verified" in extra:
        if not isinstance(extra["verified"], bool):
            problems.append("verified must be true or false")
        elif extra["verified"] and quick_like:
            problems.append("verified must be false for quick and v0")
    if "checks_run" in extra:
        checks = extra["checks_run"]
        if not (isinstance(checks, list) and all(isinstance(c, str) for c in checks)):
            problems.append("checks_run must be a list of strings")
        elif checks and quick_like:
            problems.append("checks_run must be empty for quick and v0")
    if "preflight_calls" in extra and not (
        _is_int(extra["preflight_calls"]) and extra["preflight_calls"] >= 0
    ):
        problems.append("preflight_calls must be an integer of at least 0")
    path = extra.get("panel_resolution_path")
    if "panel_resolution_path" in extra and not (
        path is None or (isinstance(path, str) and os.path.isabs(path))
    ):
        problems.append("panel_resolution_path must be an absolute path or null")
    if "invalid_calls" in extra and not (
        isinstance(extra["invalid_calls"], list)
        and all(isinstance(c, str) and c for c in extra["invalid_calls"])
    ):
        problems.append("invalid_calls must be a list of attempt ids")
    if "panel" in extra:
        panel = extra["panel"]
        if not isinstance(panel, dict):
            problems.append("panel must be an object")
        elif "seats" in panel and not (
            isinstance(panel["seats"], list)
            and all(isinstance(s, dict) for s in panel["seats"])
        ):
            problems.append("panel.seats must be a list of objects")
    if "timings" in extra:
        problems += _timings_problems(extra["timings"])
    limit = extra.get("stage_limit", "none set")
    if limit != "none set" and not (
        isinstance(limit, (int, float)) and not isinstance(limit, bool) and limit > 0
    ):
        problems.append('stage_limit must be a number above 0 or "none set"')
    for key in ("module_version", "min_cli_version"):
        if key in extra and not (isinstance(extra[key], str) and extra[key]):
            problems.append(f"{key} must be a non-empty string")
    for key in ("digests", "independence"):
        if key in extra and not isinstance(extra[key], dict):
            problems.append(f"{key} must be an object")
    return problems


def blocked_row(row_id: str, cause: str) -> dict[str, Any]:
    return {
        "id": row_id,
        "class": "OPEN",
        "status": "BLOCKED",
        "pick_option_id": None,
        "pick_text": "",
        "rationale": cause,
    }


def _graded_problems(
    request: Any, graded: list[dict[str, Any]], added: dict[str, set[str]]
) -> list[str]:
    """Problems with rows the full pipeline built itself, under the same pick rules as a graded
    reply. `added` holds, by decision id, the option ids the pipeline added to the request's."""
    problems = [p for row in graded for p in validate_row(row)]
    decisions = request["decisions"]
    if [r.get("id") for r in graded] != [d["id"] for d in decisions]:
        return [*problems, "one row for each decision, in the order of the request"]
    for decision, row in zip(decisions, graded):
        asked = {o["id"] for o in decision.get("options") or []}
        where, pick = f"row {row.get('id')}", row.get("pick_option_id")
        status = row.get("status")
        if status != "ok":
            if pick is not None:
                problems.append(f"{where}: only an ok row has a pick")
        elif pick is None:
            if asked and row.get("class") == "OPEN":
                problems.append(f"{where}: an OPEN row with options needs a pick")
        elif pick not in asked | added.get(decision["id"], set()):
            problems.append(f"{where}: option id not in the request and not added")
    return problems


def _build(
    path: Path,
    request: Any,
    rows: list[Any] | None,
    models_path: str,
    started: str,
    finished: str,
    *,
    pack_path: str | None = None,
    extra: dict[str, Any] | None = None,
    blocked: dict[str, str] | None = None,
    calls: dict[str, Any] | None = None,
    graded: list[dict[str, Any]] | None = None,
    added: dict[str, set[str]] | None = None,
    awaiting: bool = False,
) -> tuple[int, dict[str, Any] | None, list[str]]:
    """(exit code, result object or None, error lines). Touches no file."""
    problems = validate_request(request)
    if problems:
        return (EXIT_MISMATCH if wrong_schema(request) else EXIT_USAGE), None, problems
    if not (_is_utc(started) and _is_utc(finished)):
        return (
            EXIT_USAGE,
            None,
            ["started and finished must be UTC like 2026-01-02T03:04:05Z"],
        )
    if os.path.lexists(path):
        return EXIT_USAGE, None, [f"result file already exists: {path}"]
    config, depth = resolve_config_depth(request)
    blocked = blocked or {}
    problems = validate_result_extras(extra, config) if extra is not None else []
    unknown = sorted(set(blocked) - {d["id"] for d in request["decisions"]})
    problems += [f"blocked id is not a decision of the request: {i}" for i in unknown]
    if pack_path is not None and not (
        isinstance(pack_path, str) and os.path.isabs(pack_path)
    ):
        problems.append("pack_path must be an absolute path")
    if pack_path is not None and (config == V0 or not request["decisions"]):
        problems.append("pack_path must be null for v0 and for an empty request")
    needs_pack = (
        bool(request["decisions"])
        and config in CONFIG_DEPTH
        and config not in PACKLESS_CONFIGS
    )
    if needs_pack and pack_path is None:
        problems.append(f"config {config!r} writes a pack, so pack_path is required")
    if graded is not None:
        problems += _graded_problems(request, graded, added or {})
    if problems:
        return EXIT_USAGE, None, problems
    if not request["decisions"]:
        results, used = [], 0
        state, code, reason = "EMPTY", EXIT_EMPTY, "request has no decisions"
    else:
        # the pipeline builds its rows from cards, with their class: nothing to grade
        results, extras = (
            (graded, []) if graded is not None else grade_rows(request, rows)
        )
        results = [
            blocked_row(r["id"], blocked[r["id"]]) if r["id"] in blocked else r
            for r in results
        ]
        failed = [r for r in results if r["status"] == "failed"]
        stopped = [r for r in results if r["status"] == "BLOCKED"]
        reasons = [f"{r['id']}: {r['rationale']}" for r in failed + stopped] + extras
        used = 1
        if reasons:
            state, code = "PARTIAL", EXIT_PARTIAL
            reason = (
                f"{len(failed) + len(stopped)} of {len(results)} decisions "
                f"{'failed or were blocked' if stopped else 'failed'}; "
                + "; ".join(reasons)
            )
        else:
            state, code, reason = "READY", EXIT_READY, None
        if awaiting:  # a result state, never an exit code (contract section 1)
            state = "AWAITING_OWNER"
    result: dict[str, Any] = {
        "schema": SCHEMAS["result"],
        "run_id": request["run_id"],
        "config": config,
        "depth": depth,
        "state": state,
        "exit_code": code,
        "pack_path": pack_path,
        "blocked_ids": [r["id"] for r in results if r["status"] == "BLOCKED"],
        "decisions": results,
        "engine_schemas": {},
        "calls": calls
        or {
            "used": used,
            "cap": request.get("call_cap", 1),
            "by_stage": {(depth if needs_pack else "v0"): used},
        },
        "models_path": os.path.abspath(models_path),
    }
    result.update(extra or {})
    if "origin" in request:
        result["origin"] = request["origin"]
    if reason is not None:
        result["reason"] = reason
    result["started_at"] = started
    result["finished_at"] = finished
    return code, result, []


def write_atomic(path: Path, text: str, mode: int | None = None) -> None:
    """Write under a temporary name, then rename; a failure leaves no partial file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        with open(tmp, "x", encoding="utf-8") as fh:
            if (
                mode is not None
            ):  # before the first byte: the file may hold private text
                os.fchmod(fh.fileno(), mode)
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


def write_result(
    path: str | os.PathLike[str],
    request: Any,
    rows: list[Any] | None,
    models_path: str | os.PathLike[str],
    started: str,
    finished: str,
    *,
    dry_run: bool = False,
    pack_path: str | os.PathLike[str] | None = None,
    extra: dict[str, Any] | None = None,
    blocked: dict[str, str] | None = None,
    calls: dict[str, Any] | None = None,
    graded: list[dict[str, Any]] | None = None,
    added: dict[str, set[str]] | None = None,
    awaiting: bool = False,
) -> int:
    """Check the reply rows, write result.json atomically, return the exit code.

    `rows` is the reply's `decisions` list, or None when the reply did not parse
    as `{"decisions": [...]}`. Returns 0, 20, 21 (a result file is written), 22 or
    2 (nothing written), or 1 when the file cannot be written. With `dry_run`
    nothing is written and the code that would be returned is printed.

    A pipeline run also passes: `pack_path` (non-null for every named configuration except
    `v0` and `quick-worker-tier2`, null for EMPTY), `extra` (the optional fields of
    `RESULT_EXTRA_KEYS`), `blocked` (decision id to the reason, for example `cap reached`; the
    row becomes BLOCKED and the run PARTIAL) and `calls` (replaces the default call counts).
    """
    path = Path(path)
    code, result, errors = _build(
        path,
        request,
        rows,
        os.fspath(models_path),
        started,
        finished,
        pack_path=None if pack_path is None else os.fspath(pack_path),
        extra=extra,
        blocked=blocked,
        calls=calls,
        graded=graded,
        added=added,
        awaiting=awaiting,
    )
    for line in errors:
        print(line, file=sys.stderr)
    if result is None:
        if dry_run:
            print(f"dry-run: would exit {code}")
        return code
    summary = f"{result['state']} exit={code}"
    if "reason" in result:
        summary += f" reason={result['reason']}"
    if dry_run:
        print(f"dry-run: would exit {code} ({summary})")
        return code
    try:
        write_atomic(path, json.dumps(result, indent=2) + "\n")
    except OSError as exc:
        print(f"cannot write {path}: {exc}", file=sys.stderr)
        return EXIT_FAILURE
    print(f"{summary} result={path}")
    return code


RUN_CLOCK = "run-clock.json"


def write_run_clock(output_dir: str | os.PathLike[str]) -> Path:
    """Start the run's clock: `run-clock.json` gets `intake_start` (UTC now) and nothing else.

    `quick-run --prepare` adds `first_call_reserved` later; the seconds between the two are
    `timings.panel_s` (the quantity of the reversal rule). A new intake of the same folder
    starts a new clock, so an old `first_call_reserved` never survives it."""
    path = Path(output_dir) / RUN_CLOCK
    stamp = datetime.now(timezone.utc).strftime(UTC_FORMAT)
    write_atomic(path, json.dumps({"intake_start": stamp}, indent=2) + "\n")
    return path


def no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate key: {key}")
        out[key] = value
    return out


def parse_strict(text: str) -> Any:
    return json.loads(text, object_pairs_hook=no_duplicate_keys)


def _read_request(path: str) -> Any:
    try:
        return parse_strict(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"cannot read request {path}: {exc}", file=sys.stderr)
        sys.exit(EXIT_USAGE)


def _parser(name: str) -> argparse.ArgumentParser:
    return argparse.ArgumentParser(
        prog=f"superclaude review decide {name}", allow_abbrev=False
    )


def intake_main(args: list[str]) -> None:
    """`intake --request <path> [--expect-version <n>]`: exit 0, 2 or 22."""
    parser = _parser("intake")
    parser.add_argument("--request", required=True)
    parser.add_argument("--expect-version", type=int)
    ns = parser.parse_args(args)
    if ns.expect_version is not None and ns.expect_version != SCHEMA_VERSION:
        print(
            f"contract version mismatch: expected {ns.expect_version}, "
            f"this module is {SCHEMA_VERSION}",
            file=sys.stderr,
        )
        sys.exit(EXIT_MISMATCH)
    request = _read_request(ns.request)
    problems = validate_request(request)
    for line in problems:
        print(line, file=sys.stderr)
    if problems:
        sys.exit(EXIT_MISMATCH if wrong_schema(request) else EXIT_USAGE)
    off = switched_off(request)
    if off:
        print(off, file=sys.stderr)
        sys.exit(EXIT_USAGE)
    try:
        write_run_clock(request["output_dir"])
    except OSError as exc:
        print(
            f"cannot write {RUN_CLOCK} in {request['output_dir']}: {exc}",
            file=sys.stderr,
        )
        sys.exit(EXIT_FAILURE)
    print(f"ok decisions={len(request['decisions'])}")
    sys.exit(EXIT_READY)


def _cut_long_rationales(rows: list[Any] | None) -> None:
    """Cut a reply rationale over the word limit, marked ``[cut]``, so a long one does not fail
    an otherwise good answer (issue 1685). ``validate_row`` still refuses it elsewhere."""
    for row in rows or []:
        text = row.get("rationale") if isinstance(row, dict) else None
        if isinstance(text, str) and len(text.split()) > MAX_RATIONALE_WORDS:
            kept = text.split()[: MAX_RATIONALE_WORDS - 1]
            row["rationale"] = " ".join([*kept, "[cut]"])


def finalize_main(args: list[str]) -> None:
    """`finalize --request --rows --models [--dry-run] [--started T] [--finished T]`."""
    parser = _parser("finalize")
    parser.add_argument("--request", required=True)
    parser.add_argument("--rows", required=True)
    parser.add_argument("--models", required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--started")
    parser.add_argument("--finished")
    ns = parser.parse_args(args)
    request = _read_request(ns.request)
    rows = None
    # An empty request makes no model call, so its reply file is not read.
    if isinstance(request, dict) and request.get("decisions"):
        try:
            raw = Path(ns.rows).read_bytes()
        except OSError as exc:
            print(f"cannot read rows {ns.rows}: {exc}", file=sys.stderr)
            sys.exit(EXIT_USAGE)
        try:
            rows = rows_of_reply(parse_strict(raw.decode("utf-8")))
        except ValueError:
            rows = None
        _cut_long_rationales(rows)
    now = datetime.now(timezone.utc).strftime(UTC_FORMAT)
    out = "result.json"
    if isinstance(request, dict) and isinstance(request.get("output_dir"), str):
        out = os.path.join(request["output_dir"], "result.json")
    sys.exit(
        write_result(
            out,
            request,
            rows,
            ns.models,
            ns.started or now,
            ns.finished or now,
            dry_run=ns.dry_run,
        )
    )


__all__ = [
    "SCHEMAS",
    "SCHEMA_VERSION",
    "FORBIDDEN_FIELDS",
    "validate_request",
    "validate_row",
    "validate_reply",
    "validate_result_extras",
    "resolve_config_depth",
    "write_run_clock",
    "write_result",
    "intake_main",
    "finalize_main",
]
