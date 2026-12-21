"""Request, row and reply validation and result.json writing (CONTRACT layer).

Standard library only. The model reasons; this module checks and writes files
(requirements FR-A-012, FR-A-013, FR-A-015, FR-A-016, FR-A-018; contract sections
2 to 6). Exit codes: 0 READY, 20 PARTIAL, 21 EMPTY, 22 schema or version
mismatch, 2 usage (missing or forbidden key, collision), 1 only when
`result.json` cannot be written.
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
CLASSES = ("DECIDED", "LOCKED", "MOVED", "OPEN")
STATUSES = ("ok", "BLOCKED", "failed")
CONFIDENCE = ("high", "moderate", "low")
MAX_RATIONALE_WORDS = 150
BAD_REPLY = "reply is not one JSON object with a decisions list"
_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_utc(value: Any) -> bool:
    try:
        datetime.strptime(value, _TIME_FORMAT)
    except (TypeError, ValueError):
        return False
    return True


def _wrong_schema(request: Any) -> bool:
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
    if _wrong_schema(obj):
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
    if "origin" in obj and not isinstance(obj["origin"], dict):
        problems.append("origin must be an object")
    return problems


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


def _reply_rows(reply: Any) -> list[Any] | None:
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


def _grade_one(decision: dict[str, Any], matches: list[Any] | None) -> dict[str, Any]:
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


def _grade(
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
        _grade_one(d, None if rows is None else by_id.get(d["id"], []))
        for d in request["decisions"]
    ]
    return results, extras


def validate_reply(obj: Any, request: dict[str, Any]) -> list[str]:
    """Problems with a parsed model reply against its request; empty when every row is ok."""
    problems = validate_request(request)
    if problems:
        return [f"request: {p}" for p in problems]
    results, extras = _grade(request, _reply_rows(obj))
    failed = [
        f"{r['id']}: {r['rationale']}" for r in results if r["status"] == "failed"
    ]
    return failed + extras


def _build(
    path: Path,
    request: Any,
    rows: list[Any] | None,
    models_path: str,
    started: str,
    finished: str,
) -> tuple[int, dict[str, Any] | None, list[str]]:
    """(exit code, result object or None, error lines). Touches no file."""
    problems = validate_request(request)
    if problems:
        return (EXIT_MISMATCH if _wrong_schema(request) else EXIT_USAGE), None, problems
    if not (_is_utc(started) and _is_utc(finished)):
        return (
            EXIT_USAGE,
            None,
            ["started and finished must be UTC like 2026-01-02T03:04:05Z"],
        )
    if os.path.lexists(path):
        return EXIT_USAGE, None, [f"result file already exists: {path}"]
    if not request["decisions"]:
        results, used = [], 0
        state, code, reason = "EMPTY", EXIT_EMPTY, "request has no decisions"
    else:
        results, extras = _grade(request, rows)
        failed = [r for r in results if r["status"] == "failed"]
        reasons = [f"{r['id']}: {r['rationale']}" for r in failed] + extras
        used = 1
        if reasons:
            state, code = "PARTIAL", EXIT_PARTIAL
            reason = f"{len(failed)} of {len(results)} decisions failed; " + "; ".join(
                reasons
            )
        else:
            state, code, reason = "READY", EXIT_READY, None
    result: dict[str, Any] = {
        "schema": SCHEMAS["result"],
        "run_id": request["run_id"],
        "config": request.get("config", "v0"),
        "depth": request.get("depth", "standard"),
        "state": state,
        "exit_code": code,
        "pack_path": None,
        "blocked_ids": [],
        "decisions": results,
        "engine_schemas": {},
        "calls": {
            "used": used,
            "cap": request.get("call_cap", 1),
            "by_stage": {"v0": used},
        },
        "models_path": os.path.abspath(models_path),
    }
    if "origin" in request:
        result["origin"] = request["origin"]
    if reason is not None:
        result["reason"] = reason
    result["started_at"] = started
    result["finished_at"] = finished
    return code, result, []


def _write_atomic(path: Path, text: str) -> None:
    """Write under a temporary name, then rename; a failure leaves no partial file."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        with open(tmp, "x", encoding="utf-8") as fh:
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
) -> int:
    """Check the reply rows, write result.json atomically, return the exit code.

    `rows` is the reply's `decisions` list, or None when the reply did not parse
    as `{"decisions": [...]}`. Returns 0, 20, 21 (a result file is written), 22 or
    2 (nothing written), or 1 when the file cannot be written. With `dry_run`
    nothing is written and the code that would be returned is printed.
    """
    path = Path(path)
    code, result, errors = _build(
        path, request, rows, os.fspath(models_path), started, finished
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
        _write_atomic(path, json.dumps(result, indent=2) + "\n")
    except OSError as exc:
        print(f"cannot write {path}: {exc}", file=sys.stderr)
        return EXIT_FAILURE
    print(f"{summary} result={path}")
    return code


def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate key: {key}")
        out[key] = value
    return out


def _load(text: str) -> Any:
    return json.loads(text, object_pairs_hook=_no_duplicate_keys)


def _read_request(path: str) -> Any:
    try:
        return _load(Path(path).read_text(encoding="utf-8"))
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
        sys.exit(EXIT_MISMATCH if _wrong_schema(request) else EXIT_USAGE)
    print(f"ok decisions={len(request['decisions'])}")
    sys.exit(EXIT_READY)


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
            rows = _reply_rows(_load(raw.decode("utf-8")))
        except ValueError:
            rows = None
    now = datetime.now(timezone.utc).strftime(_TIME_FORMAT)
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
    "write_result",
    "intake_main",
    "finalize_main",
]
