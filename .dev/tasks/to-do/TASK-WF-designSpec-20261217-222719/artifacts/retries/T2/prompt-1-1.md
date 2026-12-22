6885fcccf3d2630a9900c9bc7eeec1abd5680d50
Review one task for spec compliance.

Task brief: ## Task 2: Implement the contract module with strict intake and finalize

Depends on: Task 1

Covers: REQ-917005, REQ-917006, REQ-917007

Write `src/superclaude/cli/review/decide/contract.py` and its tests `tests/review/decide/test_contract.py`, `test_intake.py`, `test_finalize.py`. Public names (requirements section 11.1): `SCHEMAS`, `SCHEMA_VERSION`, `FORBIDDEN_FIELDS`, `validate_request(obj) -> list[str]`, `validate_row(obj) -> list[str]`, `validate_reply(obj, request) -> list[str]`, `write_result(path, request, rows, models_path, started, finished) -> int`. Standard library only. `intake` rejects with exit 2 any request carrying `recommendation`, `pick`, `classification`, `prior_verdict`, `answer`, `owner_answer` or `human_answer` at the top level or in any `decisions[]` row, any missing required key (`schema`, `run_id`, `output_dir`, `repo`, `decisions`), and a `call_cap` below 1. `intake --expect-version <n>` is the first-run version guard: the skill passes the contract version it was written for, and a mismatch with `SCHEMA_VERSION` exits 22 with both numbers named. `finalize` validates each reply row strictly (FR-A-018): the reply is one JSON object `{"decisions":[...]}`; a reply that does not parse, a missing, duplicate or extra decision id, an option id not in the request, a `pick_option_id` of null on a row the model calls ok (cause "null pick"), a `confidence_level` outside high, moderate and low, or a rationale over 150 words makes that row `failed` with the cause named; nothing is truncated, mapped, re-asked or repaired. It writes `result.json` (schema `decide-result/1`, fields of the contract section 4 and requirements FR-A-015, `calls` as used, cap and by_stage) atomically (temporary name, then rename) and refuses with exit 2 when `result.json` already exists in `output_dir` (collision). `finalize --dry-run` validates and prints the exit code it would return and writes nothing (subject to the owner's approval of the dry run in the criteria). Exit codes (contract section 6, FR-A-016): all rows `ok` gives state READY and exit 0; any `failed` row gives PARTIAL, exit 20, a `reason`, and for that row `pick_option_id: null`, `pick_text: ""` and the cause in `rationale` (also for a one-decision request whose only row failed); no decisions gives EMPTY, exit 21, and no model call; a wrong `schema` value gives 22; a missing required key or a forbidden key gives 2; exit 1 only when `result.json` cannot be written.

Acceptance criteria:
- Tests show READY with exit 0, PARTIAL with exit 20 including a one-row request whose only row failed, EMPTY with exit 21 and zero calls, exit 22 on a wrong schema and on a version mismatch, exit 2 on each forbidden field, on a missing key, on `call_cap` 0 and on an existing `result.json`, a failed row for an oversized rationale and for a null pick, and a `--dry-run` that writes no file.
- Replay test: the same request, rows and fixed times give a byte-identical `result.json` on two runs. Mutation test: changing one required field, one option id or adding one forbidden key in a request changes the outcome as the exit-code rules say (exit 2, exit 22 or a failed row) and never silently passes.
- `validate_request` accepts the optional `depth`, `config`, `call_cap`, `max_parallel`, `stage_timeout_s` and `origin` fields of the contract section 2 and rejects a `depth` outside quick, standard and deep; `write_result` records `calls.used` and `calls.cap` so a run call cap is visible in the result file and `intake` enforces its lower bound.
- A test patches the writer to fail and asserts exit 1 and that no partial `result.json` is left behind. A compatibility test checks a written `result.json` (READY and PARTIAL) against the field names and types of contract sections 4 and 5 (M12).
- `uv run pytest tests/review/decide/test_contract.py tests/review/decide/test_intake.py tests/review/decide/test_finalize.py -v` passes, and `superclaude review decide intake` and `finalize` (wired by Task 1) call these functions.

AC ids (in the order of the Acceptance criteria list): T2.AC1, T2.AC2, T2.AC3, T2.AC4, T2.AC5
Global constraints: - Scope is Track A only (the v0 baseline and the owner30 eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). The source ends with a Revision 1 section (rules RV-1 to RV-11 and a list of defects not to repeat) written after the review of the first plan; where it differs from the design, the Revision wins for this plan. Task bodies repeat the rules a reviewer needs; the requirements hold the full text.
- Deferred to plan 2 (Tracks B and C), not built here: the card and pack pipeline (cards that pass a script gate and a blind-reader and grader gate, JSON cards with both renders and the delivery states, the seven authority labels with legends and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages), the depth option and review-panel pipeline, the decider agent, and the invocation path and decision sessions. A `Covers:` line in this plan names only what its task builds.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` under that root, never inside a study root's `cases/` folder.
- The contract sections 2 to 5 are not changed beyond the amendments already recorded in sections 5 and 6 of the contract. Eval subcommands use exit codes 0, 1 and 2 only; `/sc:decide`, `intake` and `finalize` use 0, 20, 21, 22, 1 and 2.
- Python work uses `uv run` (for example `uv run pytest tests/review/decide -v`). Primitives are edited under `src/superclaude/` and then `make sync-dev` is run; installed primitives never name a `src/superclaude/` path.
- The live (paid) model runs named in this plan (LR-0 to LR-4) are part of the plan, and LR-5 (the design's Phase 3 run) is named here but run under plan 2 (M13); the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch; if the branch must take `origin/integration` it merges it in and re-checks the freeze order proof.
- Answered by the owner: the repository is treated as public (A-1, stated in the Constraints bullet on committed files) and `glm-5.4` stands for a Tier 2 worker in v0 (A-2).
- Owner questions with defaults in force, none of which blocks a task: whether `freeze` compares the project `.claude/` copy of `refs/v0-prompt.md` instead of the `~/.claude/` copy (default yes, RV-9; the owner may override); and, only if fewer than 30 eligible past decisions exist, whether to run with n equal to that count.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: fewer than 30 eligible cases (Tasks 15 and 18), fewer than 14 eligible decisions available beyond the drawn 30 (Task 15, L6), a smoke failure of the baseline, judge, reader or main-comparison model (Task 17).
- Tasks 2 to 8 and Task 10 write disjoint files and may run in parallel after Task 1 (Task 3 also needs Task 2, and Tasks 12 and 13 need Task 2); Task 9 follows Tasks 7 and 8; Tasks 11 to 14 depend on the scorer, case and contract tasks they import and write disjoint files.
Start sha: 6885fcccf3d2630a9900c9bc7eeec1abd5680d50
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/contract.py b/src/superclaude/cli/review/decide/contract.py
index 9cb107c64..a46f67a6a 100644
--- a/src/superclaude/cli/review/decide/contract.py
+++ b/src/superclaude/cli/review/decide/contract.py
@@ -1,22 +1,492 @@
 """Request, row and reply validation and result.json writing (CONTRACT layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Standard library only. The model reasons; this module checks and writes files
+(requirements FR-A-012, FR-A-013, FR-A-015, FR-A-016, FR-A-018; contract sections
+2 to 6). Exit codes: 0 READY, 20 PARTIAL, 21 EMPTY, 22 schema or version
+mismatch, 2 usage (missing or forbidden key, collision), 1 only when
+`result.json` cannot be written.
 """
 
 from __future__ import annotations
 
+import argparse
+import json
+import os
 import sys
+from datetime import datetime, timezone
+from pathlib import Path
+from typing import Any
 
-import click
+SCHEMAS = {
+    "request": "decide-request/1",
+    "card": "decide-card/1",
+    "result": "decide-result/1",
+}
+# The number a skill passes to `intake --expect-version` (the /N of the schemas).
+SCHEMA_VERSION = 1
+FORBIDDEN_FIELDS = (
+    "recommendation",
+    "pick",
+    "classification",
+    "prior_verdict",
+    "answer",
+    "owner_answer",
+    "human_answer",
+)
+REQUIRED_KEYS = ("schema", "run_id", "output_dir", "repo", "decisions")
+
+EXIT_READY, EXIT_PARTIAL, EXIT_EMPTY = 0, 20, 21
+EXIT_MISMATCH, EXIT_FAILURE, EXIT_USAGE = 22, 1, 2
+
+REPO = "IronbellyOrg/IronClaude"
+DEPTHS = ("quick", "standard", "deep")
+CLASSES = ("DECIDED", "LOCKED", "MOVED", "OPEN")
+STATUSES = ("ok", "BLOCKED", "failed")
+CONFIDENCE = ("high", "moderate", "low")
+MAX_RATIONALE_WORDS = 150
+BAD_REPLY = "reply is not one JSON object with a decisions list"
+_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
+
+
+def _is_int(value: Any) -> bool:
+    return isinstance(value, int) and not isinstance(value, bool)
+
+
+def _is_utc(value: Any) -> bool:
+    try:
+        datetime.strptime(value, _TIME_FORMAT)
+    except (TypeError, ValueError):
+        return False
+    return True
+
+
+def _wrong_schema(request: Any) -> bool:
+    return (
+        isinstance(request, dict)
+        and "schema" in request
+        and request["schema"] != SCHEMAS["request"]
+    )
+
+
+def validate_request(obj: Any) -> list[str]:
+    """Problems with a decide-request/1 object (contract section 2); empty when valid."""
+    if not isinstance(obj, dict):
+        return ["request is not a JSON object"]
+    problems = [f"missing required key: 1" for k in REQUIRED_KEYS if k not in obj]
+    if _wrong_schema(obj):
+        problems.append(
+            f"wrong schema {obj['schema']!r}, expected {SCHEMAS['request']!r}"
+        )
+    problems += [f"forbidden field: 1" for k in FORBIDDEN_FIELDS if k in obj]
+    if "run_id" in obj and not (isinstance(obj["run_id"], str) and obj["run_id"]):
+        problems.append("run_id must be a non-empty string")
+    if "output_dir" in obj and not (
+        isinstance(obj["output_dir"], str) and os.path.isabs(obj["output_dir"])
+    ):
+        problems.append("output_dir must be an absolute path")
+    if "repo" in obj and obj["repo"] != REPO:
+        problems.append(f"repo must be {REPO!r}")
+    if "decisions" in obj:
+        problems += _decision_problems(obj["decisions"])
+    if "depth" in obj and obj["depth"] not in DEPTHS:
+        problems.append(f"depth must be one of {', '.join(DEPTHS)}")
+    if "config" in obj and not (isinstance(obj["config"], str) and obj["config"]):
+        problems.append("config must be a non-empty string")
+    if "call_cap" in obj and not (_is_int(obj["call_cap"]) and obj["call_cap"] >= 1):
+        problems.append("call_cap must be an integer of at least 1")
+    if "max_parallel" in obj:
+        mp = obj["max_parallel"]
+        counts = list(mp.values()) if isinstance(mp, dict) else [mp]
+        if not counts or not all(_is_int(c) and c >= 1 for c in counts):
+            problems.append("max_parallel must be a number or object of numbers >= 1")
+    if "stage_timeout_s" in obj:
+        t = obj["stage_timeout_s"]
+        if isinstance(t, bool) or not isinstance(t, (int, float)) or t <= 0:
+            problems.append("stage_timeout_s must be a number above 0")
+    if "origin" in obj and not isinstance(obj["origin"], dict):
+        problems.append("origin must be an object")
+    return problems
+
+
+def _decision_problems(decisions: Any) -> list[str]:
+    if not isinstance(decisions, list):
+        return ["decisions must be a list"]
+    problems: list[str] = []
+    seen: set[str] = set()
+    for i, d in enumerate(decisions):
+        where = f"decisions[{i}]"
+        if not isinstance(d, dict):
+            problems.append(f"{where} is not an object")
+            continue
+        problems += [
+            f"forbidden field in {where}: 1" for k in FORBIDDEN_FIELDS if k in d
+        ]
+        if not (isinstance(d.get("id"), str) and d["id"]):
+            problems.append(f"{where}: id must be a non-empty string")
+        elif d["id"] in seen:
+            problems.append(f"{where}: duplicate id {d['id']}")
+        else:
+            seen.add(d["id"])
+        if not isinstance(d.get("question"), str):
+            problems.append(f"{where}: question must be a string")
+        problems += _option_problems(where, d.get("options"))
+    return problems
+
+
+def _option_problems(where: str, options: Any) -> list[str]:
+    if options is None:
+        return []
+    if not isinstance(options, list):
+        return [f"{where}: options must be a list"]
+    problems: list[str] = []
+    seen: set[str] = set()
+    for j, o in enumerate(options):
+        if not (isinstance(o, dict) and isinstance(o.get("id"), str) and o["id"]):
+            problems.append(f"{where}: options[1] needs a string id")
+        elif o["id"] in seen:
+            problems.append(f"{where}: duplicate option id {o['id']}")
+        else:
+            seen.add(o["id"])
+        if isinstance(o, dict) and not isinstance(o.get("text"), str):
+            problems.append(f"{where}: options[1] needs a string text")
+    return problems
+
+
+def validate_row(obj: Any) -> list[str]:
+    """Problems with one decisions[] row (contract section 5) as the model writes it."""
+    if not isinstance(obj, dict):
+        return ["row is not a JSON object"]
+    problems = []
+    if not (isinstance(obj.get("id"), str) and obj["id"]):
+        problems.append("id must be a non-empty string")
+    problems += [
+        f"missing key: 1"
+        for k in ("pick_option_id", "pick_text", "rationale")
+        if k not in obj
+    ]
+    pick = obj.get("pick_option_id")
+    if pick is not None and not (isinstance(pick, str) and pick):
+        problems.append("pick_option_id must be a non-empty string or null")
+    if "pick_text" in obj and not isinstance(obj["pick_text"], str):
+        problems.append("pick_text must be a string")
+    if "rationale" in obj:
+        text = obj["rationale"]
+        if not isinstance(text, str):
+            problems.append("rationale must be a string")
+        elif len(text.split()) > MAX_RATIONALE_WORDS:
+            problems.append(
+                f"rationale over {MAX_RATIONALE_WORDS} words ({len(text.split())})"
+            )
+    if "confidence_level" in obj and obj["confidence_level"] not in CONFIDENCE:
+        problems.append("confidence_level must be high, moderate or low")
+    if "class" in obj and obj["class"] not in CLASSES:
+        problems.append("class must be DECIDED, LOCKED, MOVED or OPEN")
+    if "status" in obj and obj["status"] not in STATUSES:
+        problems.append("status must be ok, BLOCKED or failed")
+    return problems
+
+
+def _reply_rows(reply: Any) -> list[Any] | None:
+    ok = isinstance(reply, dict) and isinstance(reply.get("decisions"), list)
+    return reply["decisions"] if ok else None
+
+
+def _failed_row(row_id: str, cause: str) -> dict[str, Any]:
+    return {
+        "id": row_id,
+        "class": "OPEN",
+        "status": "failed",
+        "pick_option_id": None,
+        "pick_text": "",
+        "rationale": cause,
+    }
+
+
+def _grade_one(decision: dict[str, Any], matches: list[Any] | None) -> dict[str, Any]:
+    """One result row for one request decision; nothing is repaired."""
+    rid = decision["id"]
+    if matches is None:
+        return _failed_row(rid, BAD_REPLY)
+    if not matches:
+        return _failed_row(rid, "missing decision id")
+    if len(matches) > 1:
+        return _failed_row(rid, "duplicate decision id")
+    row = matches[0]
+    problems = validate_row(row)
+    if problems:
+        return _failed_row(rid, "; ".join(problems))
+    if row.get("status", "ok") != "ok":
+        return _failed_row(rid, "reply row status must be ok or absent")
+    option_ids = {o["id"] for o in decision.get("options") or []}
+    pick = row["pick_option_id"]
+    if pick is None and option_ids:
+        return _failed_row(rid, "null pick")
+    if pick is not None and pick not in option_ids:
+        return _failed_row(rid, "option id not in the request")
+    out = {
+        "id": rid,
+        "class": "OPEN",
+        "status": "ok",
+        "pick_option_id": pick,
+        "pick_text": row["pick_text"],
+    }
+    if "confidence_level" in row:
+        out["confidence_level"] = row["confidence_level"]
+    out["rationale"] = row["rationale"]
+    return out
+
+
+def _grade(
+    request: dict[str, Any], rows: list[Any] | None
+) -> tuple[list[dict[str, Any]], list[str]]:
+    """Result rows in request order, plus reply rows that match no decision."""
+    wanted = {d["id"] for d in request["decisions"]}
+    by_id: dict[str, list[Any]] = {}
+    extras: list[str] = []
+    for i, row in enumerate(rows or []):
+        rid = row.get("id") if isinstance(row, dict) else None
+        if not (isinstance(rid, str) and rid):
+            extras.append(f"reply row {i} has no usable id")
+        elif rid not in wanted:
+            extras.append(f"extra decision id: {rid}")
+        else:
+            by_id.setdefault(rid, []).append(row)
+    results = [
+        _grade_one(d, None if rows is None else by_id.get(d["id"], []))
+        for d in request["decisions"]
+    ]
+    return results, extras
+
+
+def validate_reply(obj: Any, request: dict[str, Any]) -> list[str]:
+    """Problems with a parsed model reply against its request; empty when every row is ok."""
+    problems = validate_request(request)
+    if problems:
+        return [f"request: {p}" for p in problems]
+    results, extras = _grade(request, _reply_rows(obj))
+    failed = [
+        f"{r['id']}: {r['rationale']}" for r in results if r["status"] == "failed"
+    ]
+    return failed + extras
+
+
+def _build(
+    path: Path,
+    request: Any,
+    rows: list[Any] | None,
+    models_path: str,
+    started: str,
+    finished: str,
+) -> tuple[int, dict[str, Any] | None, list[str]]:
+    """(exit code, result object or None, error lines). Touches no file."""
+    problems = validate_request(request)
+    if problems:
+        return (EXIT_MISMATCH if _wrong_schema(request) else EXIT_USAGE), None, problems
+    if not (_is_utc(started) and _is_utc(finished)):
+        return (
+            EXIT_USAGE,
+            None,
+            ["started and finished must be UTC like 2026-01-02T03:04:05Z"],
+        )
+    if os.path.lexists(path):
+        return EXIT_USAGE, None, [f"result file already exists: {path}"]
+    if not request["decisions"]:
+        results, used = [], 0
+        state, code, reason = "EMPTY", EXIT_EMPTY, "request has no decisions"
+    else:
+        results, extras = _grade(request, rows)
+        failed = [r for r in results if r["status"] == "failed"]
+        reasons = [f"{r['id']}: {r['rationale']}" for r in failed] + extras
+        used = 1
+        if reasons:
+            state, code = "PARTIAL", EXIT_PARTIAL
+            reason = f"{len(failed)} of {len(results)} decisions failed; " + "; ".join(
+                reasons
+            )
+        else:
+            state, code, reason = "READY", EXIT_READY, None
+    result: dict[str, Any] = {
+        "schema": SCHEMAS["result"],
+        "run_id": request["run_id"],
+        "config": request.get("config", "v0"),
+        "depth": request.get("depth", "standard"),
+        "state": state,
+        "exit_code": code,
+        "pack_path": None,
+        "blocked_ids": [],
+        "decisions": results,
+        "engine_schemas": {},
+        "calls": {
+            "used": used,
+            "cap": request.get("call_cap", 1),
+            "by_stage": {"v0": used},
+        },
+        "models_path": os.path.abspath(models_path),
+    }
+    if "origin" in request:
+        result["origin"] = request["origin"]
+    if reason is not None:
+        result["reason"] = reason
+    result["started_at"] = started
+    result["finished_at"] = finished
+    return code, result, []
+
+
+def _write_atomic(path: Path, text: str) -> None:
+    """Write under a temporary name, then rename; a failure leaves no partial file."""
+    path.parent.mkdir(parents=True, exist_ok=True)
+    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
+    try:
+        with open(tmp, "x", encoding="utf-8") as fh:
+            fh.write(text)
+            fh.flush()
+            os.fsync(fh.fileno())
+        os.replace(tmp, path)
+    except BaseException:
+        tmp.unlink(missing_ok=True)
+        raise
+
+
+def write_result(
+    path: str | os.PathLike[str],
+    request: Any,
+    rows: list[Any] | None,
+    models_path: str | os.PathLike[str],
+    started: str,
+    finished: str,
+    *,
+    dry_run: bool = False,
+) -> int:
+    """Check the reply rows, write result.json atomically, return the exit code.
+
+    `rows` is the reply's `decisions` list, or None when the reply did not parse
+    as `{"decisions": [...]}`. Returns 0, 20, 21 (a result file is written), 22 or
+    2 (nothing written), or 1 when the file cannot be written. With `dry_run`
+    nothing is written and the code that would be returned is printed.
+    """
+    path = Path(path)
+    code, result, errors = _build(
+        path, request, rows, os.fspath(models_path), started, finished
+    )
+    for line in errors:
+        print(line, file=sys.stderr)
+    if result is None:
+        if dry_run:
+            print(f"dry-run: would exit {code}")
+        return code
+    summary = f"{result['state']} exit={code}"
+    if "reason" in result:
+        summary += f" reason={result['reason']}"
+    if dry_run:
+        print(f"dry-run: would exit {code} ({summary})")
+        return code
+    try:
+        _write_atomic(path, json.dumps(result, indent=2) + "\n")
+    except OSError as exc:
+        print(f"cannot write {path}: {exc}", file=sys.stderr)
+        return EXIT_FAILURE
+    print(f"{summary} result={path}")
+    return code
+
+
+def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
+    out: dict[str, Any] = {}
+    for key, value in pairs:
+        if key in out:
+            raise ValueError(f"duplicate key: {key}")
+        out[key] = value
+    return out
+
+
+def _load(text: str) -> Any:
+    return json.loads(text, object_pairs_hook=_no_duplicate_keys)
+
+
+def _read_request(path: str) -> Any:
+    try:
+        return _load(Path(path).read_text(encoding="utf-8"))
+    except (OSError, ValueError) as exc:
+        print(f"cannot read request {path}: {exc}", file=sys.stderr)
+        sys.exit(EXIT_USAGE)
+
+
+def _parser(name: str) -> argparse.ArgumentParser:
+    return argparse.ArgumentParser(
+        prog=f"superclaude review decide {name}", allow_abbrev=False
+    )
 
 
 def intake_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`intake --request <path> [--expect-version <n>]`: exit 0, 2 or 22."""
+    parser = _parser("intake")
+    parser.add_argument("--request", required=True)
+    parser.add_argument("--expect-version", type=int)
+    ns = parser.parse_args(args)
+    if ns.expect_version is not None and ns.expect_version != SCHEMA_VERSION:
+        print(
+            f"contract version mismatch: expected {ns.expect_version}, "
+            f"this module is {SCHEMA_VERSION}",
+            file=sys.stderr,
+        )
+        sys.exit(EXIT_MISMATCH)
+    request = _read_request(ns.request)
+    problems = validate_request(request)
+    for line in problems:
+        print(line, file=sys.stderr)
+    if problems:
+        sys.exit(EXIT_MISMATCH if _wrong_schema(request) else EXIT_USAGE)
+    print(f"ok decisions={len(request['decisions'])}")
+    sys.exit(EXIT_READY)
 
 
 def finalize_main(args: list[str]) -> None:
-    """Scaffolding: prints "not built yet" and exits 2 until the owning task writes it."""
-    click.echo("not built yet", err=True)
-    sys.exit(2)
+    """`finalize --request --rows --models [--dry-run] [--started T] [--finished T]`."""
+    parser = _parser("finalize")
+    parser.add_argument("--request", required=True)
+    parser.add_argument("--rows", required=True)
+    parser.add_argument("--models", required=True)
+    parser.add_argument("--dry-run", action="store_true")
+    parser.add_argument("--started")
+    parser.add_argument("--finished")
+    ns = parser.parse_args(args)
+    request = _read_request(ns.request)
+    rows = None
+    # An empty request makes no model call, so its reply file is not read.
+    if isinstance(request, dict) and request.get("decisions"):
+        try:
+            raw = Path(ns.rows).read_bytes()
+        except OSError as exc:
+            print(f"cannot read rows {ns.rows}: {exc}", file=sys.stderr)
+            sys.exit(EXIT_USAGE)
+        try:
+            rows = _reply_rows(_load(raw.decode("utf-8")))
+        except ValueError:
+            rows = None
+    now = datetime.now(timezone.utc).strftime(_TIME_FORMAT)
+    out = "result.json"
+    if isinstance(request, dict) and isinstance(request.get("output_dir"), str):
+        out = os.path.join(request["output_dir"], "result.json")
+    sys.exit(
+        write_result(
+            out,
+            request,
+            rows,
+            ns.models,
+            ns.started or now,
+            ns.finished or now,
+            dry_run=ns.dry_run,
+        )
+    )
+
+
+__all__ = [
+    "SCHEMAS",
+    "SCHEMA_VERSION",
+    "FORBIDDEN_FIELDS",
+    "validate_request",
+    "validate_row",
+    "validate_reply",
+    "write_result",
+    "intake_main",
+    "finalize_main",
+]
diff --git a/tests/review/decide/test_contract.py b/tests/review/decide/test_contract.py
new file mode 100644
index 000000000..bc22fc3c7
--- /dev/null
+++ b/tests/review/decide/test_contract.py
@@ -0,0 +1,277 @@
+"""Contract module: names, request/row/reply validation, result.json shape (synthetic data only)."""
+
+from __future__ import annotations
+
+import copy
+import json
+
+import pytest
+
+from superclaude.cli.review.decide import contract
+
+STARTED = "2026-12-17T10:00:00Z"
+FINISHED = "2026-12-17T10:00:05Z"
+
+
+def make_request(**over):
+    request = {
+        "schema": "decide-request/1",
+        "run_id": "20261217T100000Z-synthetic",
+        "output_dir": "/tmp/decide-synthetic/run",
+        "repo": "IronbellyOrg/IronClaude",
+        "config": "v0",
+        "decisions": [
+            {
+                "id": "d1",
+                "title": "Synthetic choice",
+                "question": "Which colour should the synthetic bike shed be?",
+                "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
+                "source_refs": [],
+            }
+        ],
+    }
+    request.update(over)
+    return request
+
+
+def make_row(**over):
+    row = {
+        "id": "d1",
+        "pick_option_id": "o1",
+        "pick_text": "Paint it red.",
+        "confidence_level": "moderate",
+        "rationale": "Red is cheaper and the synthetic goals favour cost.",
+    }
+    row.update(over)
+    return row
+
+
+def test_public_names():
+    assert contract.SCHEMAS == {
+        "request": "decide-request/1",
+        "card": "decide-card/1",
+        "result": "decide-result/1",
+    }
+    assert contract.SCHEMA_VERSION == 1
+    assert set(contract.FORBIDDEN_FIELDS) == {
+        "recommendation",
+        "pick",
+        "classification",
+        "prior_verdict",
+        "answer",
+        "owner_answer",
+        "human_answer",
+    }
+
+
+def test_valid_request_and_all_optional_fields():
+    assert contract.validate_request(make_request()) == []
+    full = make_request(
+        depth="deep",
+        call_cap=5,
+        max_parallel={"seat": 2},
+        stage_timeout_s=30.5,
+        origin={"kind": "eval", "requested_by": "synthetic"},
+        sources=["/tmp/a"],
+    )
+    assert contract.validate_request(full) == []
+    assert contract.validate_request(make_request(max_parallel=3)) == []
+
+
+@pytest.mark.parametrize("depth", ["quick", "standard", "deep"])
+def test_depth_values_accepted(depth):
+    assert contract.validate_request(make_request(depth=depth)) == []
+
+
+@pytest.mark.parametrize("depth", ["fast", "", None, 3, "Deep"])
+def test_depth_outside_the_three_is_rejected(depth):
+    assert contract.validate_request(make_request(depth=depth))
+
+
+@pytest.mark.parametrize("cap", [0, -1, True, 1.5, "3"])
+def test_call_cap_lower_bound_and_type(cap):
+    assert contract.validate_request(make_request(call_cap=cap))
+
+
+@pytest.mark.parametrize(
+    "key,value",
+    [
+        ("max_parallel", 0),
+        ("max_parallel", {}),
+        ("stage_timeout_s", 0),
+        ("origin", "eval"),
+        ("config", ""),
+        ("repo", "SomeOther/Repo"),
+        ("output_dir", "relative/dir"),
+        ("run_id", ""),
+    ],
+)
+def test_bad_optional_and_required_values(key, value):
+    assert contract.validate_request(make_request(**{key: value}))
+
+
+@pytest.mark.parametrize("field", contract.FORBIDDEN_FIELDS)
+def test_forbidden_field_top_level_and_in_row(field):
+    top = make_request(**{field: "x"})
+    assert any(field in p for p in contract.validate_request(top))
+    row = make_request()
+    row["decisions"][0][field] = "x"
+    assert any(field in p for p in contract.validate_request(row))
+
+
+@pytest.mark.parametrize("key", contract.REQUIRED_KEYS)
+def test_missing_required_key(key):
+    request = make_request()
+    del request[key]
+    assert any(key in p for p in contract.validate_request(request))
+
+
+def test_decision_and_option_shape_problems():
+    request = make_request()
+    request["decisions"].append(copy.deepcopy(request["decisions"][0]))
+    assert any("duplicate id" in p for p in contract.validate_request(request))
+    request = make_request()
+    request["decisions"][0]["options"].append({"id": "o1", "text": "again"})
+    assert any("duplicate option id" in p for p in contract.validate_request(request))
+    assert contract.validate_request(make_request(decisions="x"))
+    assert contract.validate_request([])
+
+
+def test_validate_row_accepts_reply_row_and_result_row():
+    assert contract.validate_row(make_row()) == []
+    assert contract.validate_row(make_row(pick_option_id=None)) == []
+    assert (
+        contract.validate_row(make_row(**{"class": "OPEN", "status": "failed"})) == []
+    )
+
+
+@pytest.mark.parametrize(
+    "over,needle",
+    [
+        ({"id": ""}, "id"),
+        ({"pick_option_id": 3}, "pick_option_id"),
+        ({"pick_text": 3}, "pick_text"),
+        ({"rationale": 3}, "rationale"),
+        ({"rationale": "word " * 151}, "150"),
+        ({"confidence_level": "certain"}, "confidence_level"),
+        ({"confidence_level": None}, "confidence_level"),
+        ({"class": "MAYBE"}, "class"),
+        ({"status": "done"}, "status"),
+    ],
+)
+def test_validate_row_problems(over, needle):
+    assert any(needle in p for p in contract.validate_row(make_row(**over)))
+
+
+def test_validate_row_exactly_150_words_passes_and_missing_keys_fail():
+    assert contract.validate_row(make_row(rationale="word " * 150)) == []
+    row = make_row()
+    del row["rationale"]
+    del row["pick_text"]
+    problems = contract.validate_row(row)
+    assert "missing key: rationale" in problems and "missing key: pick_text" in problems
+    assert contract.validate_row("nope")
+
+
+def test_validate_reply_names_each_cause():
+    request = make_request()
+    ok = {"decisions": [make_row()]}
+    assert contract.validate_reply(ok, request) == []
+    bad = contract.validate_reply(
+        {"decisions": [make_row(pick_option_id="o9")]}, request
+    )
+    assert bad == ["d1: option id not in the request"]
+    assert contract.validate_reply(None, request) == ["d1: " + contract.BAD_REPLY]
+    assert contract.validate_reply({"decisions": []}, request) == [
+        "d1: missing decision id"
+    ]
+    dup = {"decisions": [make_row(), make_row()]}
+    assert contract.validate_reply(dup, request) == ["d1: duplicate decision id"]
+    extra = {"decisions": [make_row(), make_row(id="zz")]}
+    assert contract.validate_reply(extra, request) == ["extra decision id: zz"]
+    assert contract.validate_reply(
+        {"decisions": [make_row()]}, make_request(run_id="")
+    )[0].startswith("request:")
+
+
+# ---- compatibility with contract sections 4 and 5 (M12) ----
+
+RESULT_TYPES = {
+    "schema": str,
+    "run_id": str,
+    "config": str,
+    "depth": str,
+    "state": str,
+    "exit_code": int,
+    "pack_path": type(None),
+    "blocked_ids": list,
+    "decisions": list,
+    "engine_schemas": dict,
+    "calls": dict,
+    "models_path": str,
+    "started_at": str,
+    "finished_at": str,
+}
+ROW_REQUIRED = {
+    "id": str,
+    "class": str,
+    "status": str,
+    "pick_option_id": (str, type(None)),
+    "pick_text": str,
+    "rationale": str,
+}
+
+
+def check_against_contract(result, request):
+    for key, typ in RESULT_TYPES.items():
+        assert key in result, key
+        assert isinstance(result[key], typ), key
+    assert result["schema"] == "decide-result/1"
+    assert result["state"] in {"READY", "PARTIAL", "EMPTY", "AWAITING_OWNER"}
+    assert result["exit_code"] in {0, 20, 21, 22, 1, 2}
+    assert {"used", "cap", "by_stage"} <= set(result["calls"])
+    assert isinstance(result["calls"]["used"], int)
+    assert isinstance(result["calls"]["cap"], int)
+    assert isinstance(result["calls"]["by_stage"], dict)
+    assert result["models_path"].startswith("/")
+    for stamp in (result["started_at"], result["finished_at"]):
+        assert stamp.endswith("Z")
+    assert [r["id"] for r in result["decisions"]] == [
+        d["id"] for d in request["decisions"]
+    ]
+    for row in result["decisions"]:
+        for key, typ in ROW_REQUIRED.items():
+            assert isinstance(row[key], typ), key
+        assert row["class"] in {"DECIDED", "LOCKED", "MOVED", "OPEN"}
+        assert row["status"] in {"ok", "BLOCKED", "failed"}
+        assert "card_path" not in row
+        assert len(row["rationale"].split()) <= 150
+        if "confidence_level" in row:
+            assert row["confidence_level"] in {"high", "moderate", "low"}
+        if row["status"] == "failed":
+            assert row["pick_option_id"] is None and row["pick_text"] == ""
+        assert contract.validate_row(row) == []
+    if result["state"] != "READY":
+        assert isinstance(result["reason"], str) and result["reason"]
+
+
+@pytest.mark.parametrize(
+    "rows,state,code",
+    [
+        ([make_row()], "READY", 0),
+        ([make_row(pick_option_id=None)], "PARTIAL", 20),
+    ],
+)
+def test_written_result_matches_contract_sections_4_and_5(tmp_path, rows, state, code):
+    request = make_request(output_dir=str(tmp_path), origin={"kind": "eval"})
+    out = tmp_path / "result.json"
+    assert (
+        contract.write_result(out, request, rows, "/tmp/m.jsonl", STARTED, FINISHED)
+        == code
+    )
+    result = json.loads(out.read_text())
+    assert result["state"] == state and result["exit_code"] == code
+    check_against_contract(result, request)
+    assert result["origin"] == {"kind": "eval"}
+    assert result["calls"] == {"used": 1, "cap": 1, "by_stage": {"v0": 1}}
+    assert result["depth"] == "standard" and result["config"] == "v0"
diff --git a/tests/review/decide/test_finalize.py b/tests/review/decide/test_finalize.py
new file mode 100644
index 000000000..285d6a7eb
--- /dev/null
+++ b/tests/review/decide/test_finalize.py
@@ -0,0 +1,452 @@
+"""`superclaude review decide finalize` and `write_result`: strict rows, exit codes, atomic write."""
+
+from __future__ import annotations
+
+import copy
+import json
+import os
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.main import main
+from superclaude.cli.review.decide import contract
+
+STARTED = "2026-12-17T10:00:00Z"
+FINISHED = "2026-12-17T10:00:05Z"
+MODELS = "/tmp/decide-synthetic/models.jsonl"
+
+
+def make_request(out_dir, **over):
+    request = {
+        "schema": "decide-request/1",
+        "run_id": "20261217T100000Z-synthetic",
+        "output_dir": str(out_dir),
+        "repo": "IronbellyOrg/IronClaude",
+        "config": "v0",
+        "decisions": [
+            {
+                "id": "d1",
+                "title": "Synthetic choice",
+                "question": "Which colour should the synthetic bike shed be?",
+                "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
+                "source_refs": [],
+            }
+        ],
+    }
+    request.update(over)
+    return request
+
+
+def two_decisions(out_dir, **over):
+    request = make_request(out_dir, **over)
+    second = copy.deepcopy(request["decisions"][0])
+    second["id"] = "d2"
+    request["decisions"].append(second)
+    return request
+
+
+def row(**over):
+    base = {
+        "id": "d1",
+        "pick_option_id": "o1",
+        "pick_text": "Paint it red.",
+        "confidence_level": "moderate",
+        "rationale": "Red is cheaper and the synthetic goals favour cost.",
+    }
+    base.update(over)
+    return base
+
+
+def write(tmp_path, request, rows):
+    return contract.write_result(
+        tmp_path / "result.json", request, rows, MODELS, STARTED, FINISHED
+    )
+
+
+def load(tmp_path):
+    return json.loads((tmp_path / "result.json").read_text())
+
+
+def test_ready_exit_0(tmp_path):
+    assert write(tmp_path, make_request(tmp_path), [row()]) == 0
+    result = load(tmp_path)
+    assert result["state"] == "READY" and result["exit_code"] == 0
+    assert "reason" not in result
+    assert result["decisions"] == [
+        {
+            "id": "d1",
+            "class": "OPEN",
+            "status": "ok",
+            "pick_option_id": "o1",
+            "pick_text": "Paint it red.",
+            "confidence_level": "moderate",
+            "rationale": "Red is cheaper and the synthetic goals favour cost.",
+        }
+    ]
+    assert result["models_path"] == MODELS
+    assert (result["started_at"], result["finished_at"]) == (STARTED, FINISHED)
+    assert result["pack_path"] is None and result["blocked_ids"] == []
+
+
+def test_calls_record_used_cap_and_by_stage(tmp_path):
+    write(tmp_path, make_request(tmp_path, call_cap=7), [row()])
+    assert load(tmp_path)["calls"] == {"used": 1, "cap": 7, "by_stage": {"v0": 1}}
+
+
+def test_partial_exit_20_one_failed_row_among_two(tmp_path):
+    request = two_decisions(tmp_path)
+    assert write(tmp_path, request, [row(), row(id="d2", pick_option_id="o9")]) == 20
+    result = load(tmp_path)
+    assert result["state"] == "PARTIAL" and result["exit_code"] == 20
+    assert result["decisions"][0]["status"] == "ok"
+    failed = result["decisions"][1]
+    assert failed["status"] == "failed" and failed["class"] == "OPEN"
+    assert failed["pick_option_id"] is None and failed["pick_text"] == ""
+    assert failed["rationale"] == "option id not in the request"
+    assert "d2" in result["reason"] and "1 of 2" in result["reason"]
+
+
+def test_partial_for_a_one_row_request_whose_only_row_failed(tmp_path):
+    assert write(tmp_path, make_request(tmp_path), [row(pick_option_id=None)]) == 20
+    result = load(tmp_path)
+    assert result["state"] == "PARTIAL"
+    assert [r["status"] for r in result["decisions"]] == ["failed"]
+    assert not any(r["status"] == "ok" for r in result["decisions"])
+
+
+def test_empty_exit_21_with_zero_calls_and_no_reply_needed(tmp_path):
+    request = make_request(tmp_path, decisions=[])
+    assert write(tmp_path, request, None) == 21
+    result = load(tmp_path)
+    assert result["state"] == "EMPTY" and result["exit_code"] == 21
+    assert result["decisions"] == []
+    assert result["calls"]["used"] == 0 and result["calls"]["by_stage"] == {"v0": 0}
+    assert result["reason"]
+
+
+def test_wrong_schema_exit_22_and_nothing_written(tmp_path):
+    request = make_request(tmp_path, schema="decide-request/2")
+    assert write(tmp_path, request, [row()]) == 22
+    assert not (tmp_path / "result.json").exists()
+
+
+@pytest.mark.parametrize("field", contract.FORBIDDEN_FIELDS)
+def test_forbidden_field_exit_2(tmp_path, field):
+    assert write(tmp_path, make_request(tmp_path, **{field: "x"}), [row()]) == 2
+    request = make_request(tmp_path)
+    request["decisions"][0][field] = "x"
+    assert write(tmp_path, request, [row()]) == 2
+    assert not (tmp_path / "result.json").exists()
+
+
+def test_missing_key_and_call_cap_zero_exit_2(tmp_path):
+    request = make_request(tmp_path)
+    del request["run_id"]
+    assert write(tmp_path, request, [row()]) == 2
+    assert write(tmp_path, make_request(tmp_path, call_cap=0), [row()]) == 2
+    assert write(tmp_path, "not a dict", [row()]) == 2
+    assert not (tmp_path / "result.json").exists()
+
+
+def test_existing_result_json_is_a_collision_exit_2_and_untouched(tmp_path):
+    (tmp_path / "result.json").write_text("keep me", encoding="utf-8")
+    assert write(tmp_path, make_request(tmp_path), [row()]) == 2
+    assert (tmp_path / "result.json").read_text() == "keep me"
+    assert write(tmp_path, make_request(tmp_path, decisions=[]), None) == 2
+
+
+def test_bad_times_exit_2(tmp_path):
+    out = contract.write_result(
+        tmp_path / "result.json",
+        make_request(tmp_path),
+        [row()],
+        MODELS,
+        "now",
+        FINISHED,
+    )
+    assert out == 2 and not (tmp_path / "result.json").exists()
+
+
+def test_oversized_rationale_fails_the_row_and_is_not_truncated(tmp_path):
+    assert write(tmp_path, make_request(tmp_path), [row(rationale="word " * 151)]) == 20
+    failed = load(tmp_path)["decisions"][0]
+    assert failed["status"] == "failed"
+    assert "over 150 words" in failed["rationale"] and "151" in failed["rationale"]
+    assert (
+        write(
+            tmp_path / "ok",
+            make_request(tmp_path / "ok"),
+            [row(rationale="word " * 150)],
+        )
+        == 0
+    )
+
+
+def test_null_pick_is_a_failed_row_with_that_cause(tmp_path):
+    write(tmp_path, make_request(tmp_path), [row(pick_option_id=None)])
+    failed = load(tmp_path)["decisions"][0]
+    assert failed["status"] == "failed" and failed["rationale"] == "null pick"
+
+
+def test_null_pick_is_fine_when_the_request_gave_no_options(tmp_path):
+    request = make_request(tmp_path)
+    del request["decisions"][0]["options"]
+    assert write(tmp_path, request, [row(pick_option_id=None)]) == 0
+    assert (
+        write(
+            tmp_path / "b",
+            make_request(tmp_path / "b", decisions=request["decisions"]),
+            [row(pick_option_id="o1")],
+        )
+        == 20
+    )
+
+
+@pytest.mark.parametrize(
+    "rows,cause",
+    [
+        ([], "missing decision id"),
+        ([row(), row()], "duplicate decision id"),
+        ([row(pick_option_id="zzz")], "option id not in the request"),
+        ([row(confidence_level="certain")], "confidence_level"),
+        ([row(confidence_level=None)], "confidence_level"),
+        ([row(rationale=7)], "rationale must be a string"),
+        (
+            [{"id": "d1", "pick_text": "x", "rationale": "x"}],
+            "missing key: pick_option_id",
+        ),
+        ([row(status="BLOCKED")], "status must be ok or absent"),
+        (["junk"], "missing decision id"),
+        (None, contract.BAD_REPLY),
+    ],
+)
+def test_strict_row_causes_nothing_repaired(tmp_path, rows, cause):
+    assert write(tmp_path, make_request(tmp_path), rows) == 20
+    failed = load(tmp_path)["decisions"][0]
+    assert failed["status"] == "failed"
+    assert cause in failed["rationale"]
+    assert failed["pick_option_id"] is None and failed["pick_text"] == ""
+
+
+def test_extra_decision_id_makes_the_run_partial_without_a_new_row(tmp_path):
+    assert write(tmp_path, make_request(tmp_path), [row(), row(id="zz")]) == 20
+    result = load(tmp_path)
+    assert [r["id"] for r in result["decisions"]] == ["d1"]
+    assert result["decisions"][0]["status"] == "ok"
+    assert "extra decision id: zz" in result["reason"]
+
+
+def test_ok_row_without_confidence_level_is_kept_without_one(tmp_path):
+    reply = row()
+    del reply["confidence_level"]
+    assert write(tmp_path, make_request(tmp_path), [reply]) == 0
+    assert "confidence_level" not in load(tmp_path)["decisions"][0]
+
+
+def test_model_supplied_class_is_not_trusted(tmp_path):
+    write(tmp_path, make_request(tmp_path), [row(**{"class": "DECIDED"})])
+    assert load(tmp_path)["decisions"][0]["class"] == "OPEN"
+
+
+def test_dry_run_writes_nothing_and_prints_the_code(tmp_path, capsys):
+    request = make_request(tmp_path / "never-created")
+    code = contract.write_result(
+        tmp_path / "never-created" / "result.json",
+        request,
+        [row(pick_option_id=None)],
+        MODELS,
+        STARTED,
+        FINISHED,
+        dry_run=True,
+    )
+    assert code == 20
+    assert "would exit 20" in capsys.readouterr().out
+    assert list(tmp_path.iterdir()) == []
+
+
+def test_dry_run_reports_usage_codes_too(tmp_path, capsys):
+    code = contract.write_result(
+        tmp_path / "result.json",
+        make_request(tmp_path, pick="x"),
+        [row()],
+        MODELS,
+        STARTED,
+        FINISHED,
+        dry_run=True,
+    )
+    assert code == 2 and "would exit 2" in capsys.readouterr().out
+    assert list(tmp_path.iterdir()) == []
+
+
+def test_replay_gives_byte_identical_result_json(tmp_path):
+    request_a = make_request(tmp_path / "a", origin={"kind": "eval"})
+    request_b = make_request(tmp_path / "b", origin={"kind": "eval"})
+    rows = [row(), row(id="d2", rationale="word " * 151)]
+    for req in (request_a, request_b):
+        second = copy.deepcopy(req["decisions"][0])
+        second["id"] = "d2"
+        req["decisions"].append(second)
+    a, b = tmp_path / "a" / "result.json", tmp_path / "b" / "result.json"
+    for path, req in ((a, request_a), (b, request_b)):
+        assert (
+            contract.write_result(
+                path, req, copy.deepcopy(rows), MODELS, STARTED, FINISHED
+            )
+            == 20
+        )
+    # only output_dir differs between the two requests and it is not echoed
+    assert a.read_bytes() == b.read_bytes()
+
+
+def test_mutations_change_the_outcome_as_the_rules_say(tmp_path):
+    def outcome(name, mutate, rows=None):
+        folder = tmp_path / name
+        request = make_request(folder)
+        mutate(request)
+        path = folder / "result.json"
+        code = contract.write_result(
+            path, request, [row()] if rows is None else rows, MODELS, STARTED, FINISHED
+        )
+        return code, path.exists()
+
+    assert outcome("base", lambda r: None) == (0, True)
+    for key in ("schema", "run_id", "output_dir", "repo", "decisions"):
+        code, written = outcome(f"miss-{key}", lambda r, k=key: r.pop(k))
+        assert code == 2 and not written
+    assert outcome("schema", lambda r: r.update(schema="decide-request/9")) == (
+        22,
+        False,
+    )
+    assert outcome("forbidden", lambda r: r.update(recommendation="o1")) == (2, False)
+    assert outcome("forbidden-row", lambda r: r["decisions"][0].update(pick="o1")) == (
+        2,
+        False,
+    )
+    # one changed option id: the reply's pick is no longer an option, so the row fails
+    assert outcome(
+        "opt", lambda r: r["decisions"][0]["options"][0].update(id="o7")
+    ) == (20, True)
+    # one changed decision id: the reply row now has an unknown id and the real one is missing
+    assert outcome("id", lambda r: r["decisions"][0].update(id="d7")) == (20, True)
+    assert outcome("cap", lambda r: r.update(call_cap=0)) == (2, False)
+    assert outcome("depth", lambda r: r.update(depth="x")) == (2, False)
+
+
+def test_writer_failure_exits_1_and_leaves_no_partial_file(tmp_path, monkeypatch):
+    def boom(src, dst):
+        raise OSError("disk full")
+
+    monkeypatch.setattr(os, "replace", boom)
+    assert write(tmp_path, make_request(tmp_path), [row()]) == 1
+    assert list(tmp_path.iterdir()) == []
+
+
+def test_patched_writer_failure_exits_1(tmp_path, monkeypatch):
+    def boom(path, text):
+        raise OSError("no write")
+
+    monkeypatch.setattr(contract, "_write_atomic", boom)
+    assert write(tmp_path, make_request(tmp_path), [row()]) == 1
+    assert not (tmp_path / "result.json").exists()
+
+
+def test_unwritable_output_dir_exits_1(tmp_path):
+    blocker = tmp_path / "file"
+    blocker.write_text("x", encoding="utf-8")
+    out = contract.write_result(
+        blocker / "sub" / "result.json",
+        make_request(tmp_path),
+        [row()],
+        MODELS,
+        STARTED,
+        FINISHED,
+    )
+    assert out == 1
+
+
+# ---- through the wired CLI command ----
+
+
+def finalize(tmp_path, request, reply_text, *extra):
+    req, rows = tmp_path / "request.json", tmp_path / "rows.json"
+    req.write_text(json.dumps(request), encoding="utf-8")
+    if reply_text is not None:
+        rows.write_text(reply_text, encoding="utf-8")
+    return CliRunner().invoke(
+        main,
+        [
+            "review",
+            "decide",
+            "finalize",
+            "--request",
+            str(req),
+            "--rows",
+            str(rows),
+            "--models",
+            MODELS,
+            *extra,
+        ],
+    )
+
+
+def test_finalize_cli_ready_writes_result_json(tmp_path):
+    out_dir = tmp_path / "run"
+    reply = json.dumps({"decisions": [row()]})
+    out = finalize(
+        tmp_path,
+        make_request(out_dir),
+        reply,
+        "--started",
+        STARTED,
+        "--finished",
+        FINISHED,
+    )
+    assert out.exit_code == 0 and "READY exit=0" in out.output
+    result = json.loads((out_dir / "result.json").read_text())
+    assert result["state"] == "READY" and result["started_at"] == STARTED
+    assert result["finished_at"] == FINISHED and result["models_path"] == MODELS
+    again = finalize(tmp_path, make_request(out_dir), reply)
+    assert again.exit_code == 2 and "already exists" in again.output
+
+
+def test_finalize_cli_partial_on_unparseable_reply(tmp_path):
+    out_dir = tmp_path / "run"
+    out = finalize(tmp_path, make_request(out_dir), "this is not json")
+    assert out.exit_code == 20
+    failed = json.loads((out_dir / "result.json").read_text())["decisions"][0]
+    assert failed["status"] == "failed" and contract.BAD_REPLY in failed["rationale"]
+
+
+def test_finalize_cli_reply_with_duplicate_keys_fails_the_rows(tmp_path):
+    out_dir = tmp_path / "run"
+    dup = '{"decisions": [{"id": "d1", "id": "d1"}]}'
+    assert finalize(tmp_path, make_request(out_dir), dup).exit_code == 20
+
+
+def test_finalize_cli_dry_run_writes_nothing(tmp_path):
+    out_dir = tmp_path / "run"
+    out = finalize(
+        tmp_path, make_request(out_dir), json.dumps({"decisions": [row()]}), "--dry-run"
+    )
+    assert out.exit_code == 0 and "would exit 0" in out.output
+    assert not out_dir.exists()
+
+
+def test_finalize_cli_empty_request_needs_no_reply_file(tmp_path):
+    out_dir = tmp_path / "run"
+    out = finalize(tmp_path, make_request(out_dir, decisions=[]), None)
+    assert out.exit_code == 21
+    assert json.loads((out_dir / "result.json").read_text())["calls"]["used"] == 0
+
+
+def test_finalize_cli_usage_errors_exit_2(tmp_path):
+    out_dir = tmp_path / "run"
+    assert (
+        finalize(tmp_path, make_request(out_dir), None).exit_code == 2
+    )  # no rows file
+    assert finalize(tmp_path, make_request(out_dir, pick="o1"), "{}").exit_code == 2
+    assert finalize(tmp_path, make_request(out_dir, schema="x/1"), "{}").exit_code == 22
+    bad_time = finalize(tmp_path, make_request(out_dir), "{}", "--started", "yesterday")
+    assert bad_time.exit_code == 2
+    assert CliRunner().invoke(main, ["review", "decide", "finalize"]).exit_code == 2
diff --git a/tests/review/decide/test_intake.py b/tests/review/decide/test_intake.py
new file mode 100644
index 000000000..b0e3f88e7
--- /dev/null
+++ b/tests/review/decide/test_intake.py
@@ -0,0 +1,147 @@
+"""`superclaude review decide intake`: strict request checks and the version guard."""
+
+from __future__ import annotations
+
+import json
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.main import main
+from superclaude.cli.review.decide import contract
+
+FORBIDDEN = (
+    "recommendation",
+    "pick",
+    "classification",
+    "prior_verdict",
+    "answer",
+    "owner_answer",
+    "human_answer",
+)
+
+
+def make_request(**over):
+    request = {
+        "schema": "decide-request/1",
+        "run_id": "20261217T100000Z-synthetic",
+        "output_dir": "/tmp/decide-synthetic/run",
+        "repo": "IronbellyOrg/IronClaude",
+        "config": "v0",
+        "decisions": [
+            {
+                "id": "d1",
+                "title": "Synthetic choice",
+                "question": "Which colour should the synthetic bike shed be?",
+                "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
+                "source_refs": [],
+            }
+        ],
+    }
+    request.update(over)
+    return request
+
+
+def intake(tmp_path, request, *extra, raw=None):
+    path = tmp_path / "request.json"
+    path.write_text(raw if raw is not None else json.dumps(request), encoding="utf-8")
+    return CliRunner().invoke(
+        main, ["review", "decide", "intake", "--request", str(path), *extra]
+    )
+
+
+def test_valid_request_exits_0_through_the_cli(tmp_path):
+    out = intake(tmp_path, make_request())
+    assert out.exit_code == 0
+    assert "ok decisions=1" in out.output
+
+
+def test_empty_decisions_pass_intake(tmp_path):
+    assert intake(tmp_path, make_request(decisions=[])).exit_code == 0
+
+
+@pytest.mark.parametrize("field", FORBIDDEN)
+def test_forbidden_field_at_top_level_exits_2(tmp_path, field):
+    out = intake(tmp_path, make_request(**{field: "x"}))
+    assert out.exit_code == 2
+    assert field in out.output
+
+
+@pytest.mark.parametrize("field", FORBIDDEN)
+def test_forbidden_field_in_a_decision_row_exits_2(tmp_path, field):
+    request = make_request()
+    request["decisions"][0][field] = "x"
+    out = intake(tmp_path, request)
+    assert out.exit_code == 2
+    assert field in out.output
+
+
+@pytest.mark.parametrize("key", ["schema", "run_id", "output_dir", "repo", "decisions"])
+def test_missing_required_key_exits_2(tmp_path, key):
+    request = make_request()
+    del request[key]
+    out = intake(tmp_path, request)
+    assert out.exit_code == 2
+    assert key in out.output
+
+
+@pytest.mark.parametrize("cap", [0, -3])
+def test_call_cap_below_one_exits_2(tmp_path, cap):
+    out = intake(tmp_path, make_request(call_cap=cap))
+    assert out.exit_code == 2
+    assert "call_cap" in out.output
+    assert intake(tmp_path, make_request(call_cap=1)).exit_code == 0
+
+
+def test_bad_depth_exits_2(tmp_path):
+    assert intake(tmp_path, make_request(depth="medium")).exit_code == 2
+
+
+def test_wrong_schema_exits_22(tmp_path):
+    assert intake(tmp_path, make_request(schema="decide-request/2")).exit_code == 22
+    assert intake(tmp_path, make_request(schema="other/1")).exit_code == 22
+
+
+def test_expect_version_match_passes_and_mismatch_exits_22_naming_both(tmp_path):
+    assert intake(tmp_path, make_request(), "--expect-version", "1").exit_code == 0
+    out = intake(tmp_path, make_request(), "--expect-version", "2")
+    assert out.exit_code == 22
+    assert "expected 2" in out.output
+    assert f"is {contract.SCHEMA_VERSION}" in out.output
+
+
+def test_version_guard_runs_before_request_checks(tmp_path):
+    out = intake(tmp_path, make_request(pick="x"), "--expect-version", "9")
+    assert out.exit_code == 22
+
+
+def test_expect_version_must_be_a_number(tmp_path):
+    assert intake(tmp_path, make_request(), "--expect-version", "one").exit_code == 2
+
+
+def test_unreadable_or_invalid_request_exits_2(tmp_path):
+    assert intake(tmp_path, None, raw="{not json").exit_code == 2
+    assert intake(tmp_path, None, raw="[]").exit_code == 2
+    missing = CliRunner().invoke(
+        main,
+        ["review", "decide", "intake", "--request", str(tmp_path / "nope.json")],
+    )
+    assert missing.exit_code == 2
+
+
+def test_duplicate_json_keys_are_rejected(tmp_path):
+    raw = '{"schema": "decide-request/1", "pick": "a", "pick": "b"}'
+    assert intake(tmp_path, None, raw=raw).exit_code == 2
+
+
+def test_missing_request_option_exits_2():
+    out = CliRunner().invoke(main, ["review", "decide", "intake"])
+    assert out.exit_code == 2
+
+
+def test_intake_main_called_directly_exits_via_systemexit(tmp_path):
+    path = tmp_path / "r.json"
+    path.write_text(json.dumps(make_request(pick="x")), encoding="utf-8")
+    with pytest.raises(SystemExit) as info:
+        contract.intake_main(["--request", str(path)])
+    assert info.value.code == 2

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
