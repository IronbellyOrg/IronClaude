56a0e98024a3b021e62ba0277d2d45b2326903d3
Review one task for spec compliance.

Task brief: ## Task 9: Implement call readers, the score computation and the score-time guards

Depends on: Task 7, Task 8

Write `src/superclaude/cli/review/decide/eval/calls.py` and `score.py` and `tests/review/decide/eval/test_score.py`, `test_calls.py`, `test_score_guards.py` (standard library only). `calls.read_calls(models_path) -> list[dict]` accepts the `models.jsonl` row form of requirements FR-A-017 (`run_id`, `config`, `role`, `call_id`, `requested_model`, `launched_model`, `served_model`, `proof`, `status`, `effort`, `proxy_slot`, `seconds`, `tokens_in`, `tokens_out`, `outcome`, `evidence_ref`) and `review-telemetry/1` records that carry the `call_evidence` group (`src/superclaude/cli/review/telemetry.py` lines 122 to 133); `calls.py` also defines the run-state file (`run-state.json`: one entry per call with state pending, running, complete-valid, complete-invalid or interrupted, and `freeze_root`) that Task 13 writes and `score` reads. `score.py` implements requirements section 8: per-call outcome against the owner (agree; else the cached verdict of (arm option, owner option) as better, worse, equal or unknown; `failed` when the row is failed, counting against the arm); Q the not-worse rate per arm with a case-resampling bootstrap interval and the all-unknown-as-failure and as-success bounds; agreement with Wilson intervals as a diagnostic; better, worse, equal and unknown counts with per-repeat rates only when that repeat has at least 10 differing calls; arm-against-baseline pairs of repeat i with repeat i scored +1, -1 or 0 (FR-A-074), k+ and k-, the exact sign test, and the outcomes BETTER, WORSE, NOT SHOWN WORSE and LEANS WORSE with the interval and minimum-split lines of FR-A-075; COMPARABLE and NO VERDICT (fewer than ceil(0.9 n) comparable cases, or more than 10 percent unresolved required pairs, or failed calibration or isolation; FR-A-076) with the worst-case sensitivity; UNINFORMATIVE when k+ plus k- is below 6 or the equal share exceeds 0.5 (FR-A-077); the pre-registered comparison roles of FR-A-079; and the `decide-eval-scores/2` file of FR-A-078, which carries `freeze_root` and the all-repeats-agree share per arm as `stability.all_agree_share` (FR-A-056, FR-A-078; N1), computed over the arm's valid cases only, using only the valid repeats of each (a case is valid when at least 2 of its 3 repeats are VALID, FR-A-057); the left-out cases are counted in `invalid.cases` and the kept ones in `valid_cases` (FR-A-078; GAP-3; M2). The score-time guards have one owner, this task (RV-10): `assert_not_scored` (a second `score` exits 1 `E-ALREADY-SCORED`), the refusal while any call in the run-state file is pending or running, and the `freeze_root` check of every run, judgment and verdict file against the manifest value passed in by the CLI entry, which runs `verify` first. This task also defines the private scores file `scores-private.json` with the fields the report needs (per-case rows, the arm's rationale, results on `later_reversed` cases, the owner's and each arm's matches with the removed recommendation). The word "equivalent" is never produced and the line "Not an equivalence result; offloading is the owner's call." is always attached to an outcome.

Acceptance criteria:
- Tests cover per-call scoring, failed rows counting against the arm, both rows failed scoring 0, unknown verdicts, COMPARABLE, NO VERDICT, UNINFORMATIVE, the worst case, `unjudged` never counted as equal, that `stability.all_agree_share` is present and correct per arm in `scores.json` on synthetic inputs (calls and judgments; N2), with a case having fewer than 2 VALID repeats left out of the share and counted in `invalid.cases`, and `valid_cases` counting the kept ones (GAP-3; M2), and that the same inputs give byte-identical `scores.json` apart from `scored_at`.
- `test_score_guards.py` shows, with fake run-state and manifest files: a second score exits `E-ALREADY-SCORED`, a pending or running call blocks scoring, an input file with a different `freeze_root` is refused, and a missing run-state file is refused.
- A test asserts the string "equivalent" never appears in any generated outcome text.
- `uv run pytest tests/review/decide/eval/test_score.py tests/review/decide/eval/test_calls.py tests/review/decide/eval/test_score_guards.py -v` passes; the modules import only the standard library and each other.

AC ids (in the order of the Acceptance criteria list): T9.AC1, T9.AC2, T9.AC3, T9.AC4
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
Start sha: 56a0e98024a3b021e62ba0277d2d45b2326903d3
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/calls.py b/src/superclaude/cli/review/decide/eval/calls.py
index 3e9299d8b..27e469bad 100644
--- a/src/superclaude/cli/review/decide/eval/calls.py
+++ b/src/superclaude/cli/review/decide/eval/calls.py
@@ -1,4 +1,315 @@
-"""Call records and call accounting (CORE layer).
+"""Call rows and the run-state file (CORE layer, standard library only).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: FR-A-017 (the `models.jsonl` row), FR-A-102 (completion records, interrupted
+calls), FR-A-105 (`score` refuses while a call is pending or running), RV-10 (the run-state
+file has one owner for its format: this module; the supervisor writes it, `score` reads it).
+
+`read_calls(models_path)` is the only way the CORE layer reads model evidence. It accepts
+two forms in one file, one JSON object per line:
+
+- the FR-A-017 row: the 16 keys of `ROW_FIELDS`, with `status` and `proof` taking the
+  values of the review telemetry `call_evidence` group;
+- a `review-telemetry/1` record that carries a `call_evidence` group (a `reviewer_run`).
+  A telemetry record without that group is not a call row and is left out. Its fields
+  are mapped onto the FR-A-017 names; names the record cannot supply are null.
+
+Every returned dict has the 16 FR-A-017 keys plus `form` (`"models.jsonl"` or
+`"review-telemetry/1"`). Nothing is repaired: a bad row raises `CallsError`.
+
+The run-state file `run-state.json` has one entry per call attempt:
+
+    {"schema": "decide-eval-run-state/1", "study_id": "...", "freeze_root": "...",
+     "calls": [{"call_id", "arm_id", "case_id", "repeat", "unit", "attempt", "state",
+                "updated_at"}]}
+
+`unit` names the call's place in its cell (`v0`, `seat-1`, `chair`, ...); a retry is a new
+entry with the same unit and a higher `attempt`. `state` is one of `CALL_STATES`. The
+effective state of a unit is the state of its highest attempt.
 """
+
+from __future__ import annotations
+
+import json
+import os
+import tempfile
+from pathlib import Path
+from typing import Any
+
+ROW_FIELDS = (
+    "run_id",
+    "config",
+    "role",
+    "call_id",
+    "requested_model",
+    "launched_model",
+    "served_model",
+    "proof",
+    "status",
+    "effort",
+    "proxy_slot",
+    "seconds",
+    "tokens_in",
+    "tokens_out",
+    "outcome",
+    "evidence_ref",
+)
+ROLES = ("v0", "seat", "chair", "judge", "reader")
+# Values of the telemetry `call_evidence` group (src/superclaude/cli/review/telemetry.py);
+# a test pins these copies against the telemetry module.
+PROOFS = ("gateway", "transcript", "label-only", "none")
+STATUSES = ("served", "substituted", "unserved", "unknown")
+TELEMETRY_SCHEMA = "review-telemetry/1"
+
+RUN_STATE_FILE = "run-state.json"
+RUN_STATE_SCHEMA = "decide-eval-run-state/1"
+CALL_STATES = (
+    "pending",
+    "running",
+    "complete-valid",
+    "complete-invalid",
+    "interrupted",
+)
+OPEN_STATES = ("pending", "running")  # FR-A-105: these block `score`
+_ENTRY_KEYS = ("call_id", "arm_id", "case_id", "repeat", "unit", "attempt", "state")
+
+
+class CallsError(Exception):
+    """A bad row or run-state file; `code` is the label printed on exit 1."""
+
+    def __init__(self, message: str, code: str = "E-CALLS") -> None:
+        super().__init__(message)
+        self.code = code
+
+
+# ---------------------------------------------------------------- models.jsonl
+
+
+def _is_count(value: Any) -> bool:
+    return value is None or (
+        isinstance(value, int) and not isinstance(value, bool) and value >= 0
+    )
+
+
+def _is_number(value: Any) -> bool:
+    return value is None or (
+        isinstance(value, (int, float)) and not isinstance(value, bool)
+    )
+
+
+def _check_evidence(where: str, proof: Any, status: Any) -> None:
+    if proof not in PROOFS:
+        raise CallsError(
+            f"{where}: proof must be one of {', '.join(PROOFS)}", "E-CALLS-ROW"
+        )
+    if status not in STATUSES:
+        raise CallsError(
+            f"{where}: status must be one of {', '.join(STATUSES)}", "E-CALLS-ROW"
+        )
+
+
+def _row_form(where: str, obj: dict[str, Any]) -> dict[str, Any]:
+    missing = [k for k in ROW_FIELDS if k not in obj]
+    if missing:
+        raise CallsError(f"{where}: missing field {', '.join(missing)}", "E-CALLS-ROW")
+    _check_evidence(where, obj["proof"], obj["status"])
+    for key in ("call_id", "requested_model", "launched_model"):
+        if not (isinstance(obj[key], str) and obj[key]):
+            raise CallsError(
+                f"{where}: {key} must be a non-empty string", "E-CALLS-ROW"
+            )
+    if obj["role"] not in ROLES:
+        raise CallsError(
+            f"{where}: role must be one of {', '.join(ROLES)}", "E-CALLS-ROW"
+        )
+    if not (_is_count(obj["tokens_in"]) and _is_count(obj["tokens_out"])):
+        raise CallsError(
+            f"{where}: tokens must be non-negative integers or null", "E-CALLS-ROW"
+        )
+    if not _is_number(obj["seconds"]):
+        raise CallsError(f"{where}: seconds must be a number or null", "E-CALLS-ROW")
+    row = {k: obj[k] for k in ROW_FIELDS}
+    row["form"] = "models.jsonl"
+    return row
+
+
+def _group(rec: dict[str, Any], name: str) -> dict[str, Any]:
+    sub = rec.get(name)
+    return sub if isinstance(sub, dict) else {}
+
+
+def _telemetry_form(where: str, rec: dict[str, Any]) -> dict[str, Any] | None:
+    evidence = rec.get("call_evidence")
+    if evidence is None:
+        return None
+    if not isinstance(evidence, dict) or any(
+        k not in evidence for k in ("served_model", "proof", "status")
+    ):
+        raise CallsError(
+            f"{where}: call_evidence needs served_model, proof and status",
+            "E-CALLS-ROW",
+        )
+    _check_evidence(where, evidence["proof"], evidence["status"])
+    model, cost = _group(rec, "model"), _group(rec, "cost")
+    row: dict[str, Any] = dict.fromkeys(ROW_FIELDS)
+    row.update(
+        run_id=rec.get("run_id"),
+        call_id=rec.get("record_id"),
+        requested_model=model.get("resolved"),
+        launched_model=model.get("launch"),
+        served_model=evidence["served_model"],
+        proof=evidence["proof"],
+        status=evidence["status"],
+        seconds=cost.get("wall_s"),
+        tokens_in=cost.get("tokens_in"),
+        tokens_out=cost.get("tokens_out"),
+    )
+    row["form"] = TELEMETRY_SCHEMA
+    return row
+
+
+def read_calls(models_path: str | os.PathLike[str]) -> list[dict[str, Any]]:
+    """Every call row of a `models.jsonl` file (both forms above), in file order."""
+    path = Path(models_path)
+    try:
+        lines = path.read_text(encoding="utf-8").splitlines()
+    except OSError as exc:
+        raise CallsError(f"cannot read {path}: {exc}", "E-CALLS-READ") from exc
+    rows: list[dict[str, Any]] = []
+    for number, line in enumerate(lines, start=1):
+        if not line.strip():
+            continue
+        where = f"{path.name}:{number}"
+        try:
+            obj = json.loads(line)
+        except json.JSONDecodeError as exc:
+            raise CallsError(f"{where}: not JSON ({exc})", "E-CALLS-ROW") from exc
+        if not isinstance(obj, dict):
+            raise CallsError(f"{where}: not a JSON object", "E-CALLS-ROW")
+        if obj.get("schema_version") == TELEMETRY_SCHEMA:
+            row = _telemetry_form(where, obj)
+            if row is not None:
+                rows.append(row)
+        else:
+            rows.append(_row_form(where, obj))
+    return rows
+
+
+# ---------------------------------------------------------------- run-state file
+
+
+def new_run_state(study_id: str, freeze_root: str) -> dict[str, Any]:
+    """An empty run-state object for a study."""
+    return {
+        "schema": RUN_STATE_SCHEMA,
+        "study_id": study_id,
+        "freeze_root": freeze_root,
+        "calls": [],
+    }
+
+
+def _is_index(value: Any) -> bool:
+    return isinstance(value, int) and not isinstance(value, bool) and value >= 1
+
+
+def validate_run_state(obj: Any) -> list[str]:
+    """Problems with a run-state object (empty when valid)."""
+    if not isinstance(obj, dict):
+        return ["run state is not a JSON object"]
+    problems: list[str] = []
+    if obj.get("schema") != RUN_STATE_SCHEMA:
+        problems.append(f"schema must be {RUN_STATE_SCHEMA!r}")
+    if not (isinstance(obj.get("freeze_root"), str) and obj["freeze_root"]):
+        problems.append("freeze_root must be a non-empty string")
+    calls = obj.get("calls")
+    if not isinstance(calls, list):
+        return [*problems, "calls must be a list"]
+    seen: set[Any] = set()
+    for i, entry in enumerate(calls):
+        where = f"calls[{i}]"
+        if not isinstance(entry, dict):
+            problems.append(f"{where} is not an object")
+            continue
+        problems.extend(f"{where} lacks {k}" for k in _ENTRY_KEYS if k not in entry)
+        if entry.get("state") not in CALL_STATES:
+            problems.append(f"{where}: state must be one of {', '.join(CALL_STATES)}")
+        problems.extend(
+            f"{where}: {k} must be an integer of 1 or more"
+            for k in ("repeat", "attempt")
+            if k in entry and not _is_index(entry[k])
+        )
+        if entry.get("call_id") in seen:
+            problems.append(f"{where}: duplicate call_id {entry.get('call_id')}")
+        seen.add(entry.get("call_id"))
+    return problems
+
+
+def read_run_state(path: str | os.PathLike[str]) -> dict[str, Any]:
+    """The run-state file; a missing or invalid file raises `CallsError` (`E-NO-RUN-STATE`,
+    `E-RUN-STATE`). Scoring never proceeds without it."""
+    p = Path(path)
+    try:
+        text = p.read_text(encoding="utf-8")
+    except OSError as exc:
+        raise CallsError(
+            f"run-state file is missing or unreadable: {p} ({exc})", "E-NO-RUN-STATE"
+        ) from exc
+    try:
+        obj = json.loads(text)
+    except json.JSONDecodeError as exc:
+        raise CallsError(f"{p}: not JSON ({exc})", "E-RUN-STATE") from exc
+    problems = validate_run_state(obj)
+    if problems:
+        raise CallsError(f"{p}: " + "; ".join(problems), "E-RUN-STATE")
+    return obj
+
+
+def write_run_state(path: str | os.PathLike[str], state: dict[str, Any]) -> None:
+    """Write the run-state file atomically (temporary name, then rename)."""
+    problems = validate_run_state(state)
+    if problems:
+        raise CallsError("; ".join(problems), "E-RUN-STATE")
+    p = Path(path)
+    p.parent.mkdir(parents=True, exist_ok=True)
+    fd, tmp = tempfile.mkstemp(dir=p.parent, prefix=p.name + ".", suffix=".tmp")
+    try:
+        with os.fdopen(fd, "w", encoding="utf-8") as handle:
+            handle.write(json.dumps(state, indent=2, sort_keys=True) + "\n")
+        os.replace(tmp, p)
+    except BaseException:
+        if os.path.exists(tmp):
+            os.unlink(tmp)
+        raise
+
+
+def record_call(state: dict[str, Any], entry: dict[str, Any]) -> None:
+    """Add a call entry or replace the entry with the same `call_id` (in memory)."""
+    for i, old in enumerate(state["calls"]):
+        if old["call_id"] == entry["call_id"]:
+            state["calls"][i] = dict(entry)
+            return
+    state["calls"].append(dict(entry))
+
+
+def effective_units(
+    state: dict[str, Any],
+) -> dict[tuple[str, str, int], dict[str, dict[str, Any]]]:
+    """`{(arm_id, case_id, repeat): {unit: entry of the highest attempt}}`."""
+    cells: dict[tuple[str, str, int], dict[str, dict[str, Any]]] = {}
+    for entry in state["calls"]:
+        units = cells.setdefault(
+            (entry["arm_id"], entry["case_id"], entry["repeat"]), {}
+        )
+        old = units.get(entry["unit"])
+        if old is None or entry["attempt"] > old["attempt"]:
+            units[entry["unit"]] = entry
+    return cells
+
+
+def blocking_calls(state: dict[str, Any]) -> list[dict[str, Any]]:
+    """Entries that block scoring: any entry still pending or running (FR-A-105), and any
+    unit whose effective (latest attempt) state is interrupted (FR-A-102: an interrupted
+    call blocks scoring until a retry under FR-A-103 supersedes it)."""
+    blocked = [e for e in state["calls"] if e["state"] in OPEN_STATES]
+    for units in effective_units(state).values():
+        blocked.extend(e for e in units.values() if e["state"] == "interrupted")
+    return blocked
diff --git a/src/superclaude/cli/review/decide/eval/cases.py b/src/superclaude/cli/review/decide/eval/cases.py
index d89e79908..d85b2a3e3 100644
--- a/src/superclaude/cli/review/decide/eval/cases.py
+++ b/src/superclaude/cli/review/decide/eval/cases.py
@@ -63,6 +63,8 @@ KEY_OPENERS: tuple[str, ...] = (
     f"{_PKG}.leak.check_case",
     f"{_PKG}.leak.audit_study",
     f"{_PKG}.leak.guard_staged",
+    f"{_PKG}.score.load_inputs",
+    f"{_PKG}.score.score_study",
 )
 
 DOMAINS = ("models", "process", "release", "tooling", "orchestration", "other")
diff --git a/src/superclaude/cli/review/decide/eval/score.py b/src/superclaude/cli/review/decide/eval/score.py
index 406bb3d17..0f036237b 100644
--- a/src/superclaude/cli/review/decide/eval/score.py
+++ b/src/superclaude/cli/review/decide/eval/score.py
@@ -1,4 +1,1159 @@
-"""Score formulas (CORE layer).
+"""Score formulas, the decision ladder, the scores files and the score-time guards (CORE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: section 8 (FR-A-070 to FR-A-079, FR-A-078 the file), FR-A-056 and FR-A-057
+(stability, valid cases), FR-A-084 and FR-A-085 (score once, pilot), FR-A-102 and FR-A-105
+(interrupted, pending and running calls block scoring), RV-10 (the guards live here).
+Standard library plus its sibling modules `calls`, `cases`, `judge`, `leak` and `stats`.
+
+Public entry (called by `runner.score_main`, which runs `verify` first):
+
+    score_study(study_dir, manifest_freeze_root, *, calibration_passed, isolation_ok,
+                public_dir=None, plan=None, arm_ids=None, extra_comparisons=(), now=None)
+
+Guards, in order, before any key file is opened: private-root check, `assert_not_scored`
+(`E-ALREADY-SCORED`), the run-state file (`E-NO-RUN-STATE`; a call pending or running, or a
+unit whose latest attempt is interrupted, gives `E-CALLS-OPEN`), and the `freeze_root` of the
+run-state file and of every `eval/complete.json` and `verdict.json` (`E-FREEZE-ROOT`).
+Every guard exits 1.
+
+Study files read (private root, layout of requirements section 6.3):
+
+- `study.json`: `study_id`, `repeats` (default 3), `pilot` (default false), `E` (optional).
+- `cases/<id>.public.json`, `keys/<id>.key.json` (keys opened only by `load_inputs`).
+- `runs/<arm>/<case>/run-<i>/out/result.json` (a `decide-result/1` file; row 0 is read),
+  `out/models.jsonl` and `seats/*/out/models.jsonl` (rows of `calls.read_calls`) and
+  `eval/complete.json` (carries `freeze_root`).
+- `judgments/<case>/<pair_key>/<judge>-<order>/verdict.json`: `freeze_root` and `verdict`,
+  the verdict in option ids (`o2`, `equal`, `insufficient_evidence`, `unjudged`); optional
+  `decisive_factor` and `reason`. The directory name `<judge>-<order>` is split at its last
+  dash. Each judge needs two order folders per pair; a missing one counts as `unjudged`.
+- `run-state.json` (see `calls.py`), `arms.json` (optional), `analysis-plan.md` (optional).
+
+Written: `scores/scores-private.json` in the study folder (everything the report needs,
+including case text-free ids, the arms' rationales and the judges' reasons) and
+`scores/scores.json` in `public_dir` (default: the study folder), schema
+`decide-eval-scores/2`, opaque case ids only. A pilot study (`study.json` `pilot: true`)
+writes `pilot-scores.json` and `pilot-scores-private.json` instead (FR-A-085).
+
+Output is deterministic: same inputs and same `now` give the same bytes; `scored_at` is the
+only field that changes with the clock.
+
+Interpretations where the requirements are open (each is also listed in the task report):
+
+- k+ and k- count COMPARABLE cases only; every non-comparable case enters only through the
+  worst-case sensitivity (FR-A-076).
+- n in `ceil(0.9 n)` is the number of study cases.
+- A case with no call of known outcome has no Q value and is left out of the mean; the
+  unknown bounds still count all its calls.
+- A failed row never "agrees" for stability: a case with a failed valid repeat is not
+  all-agree.
+- UNINFORMATIVE replaces NOT SHOWN WORSE and LEANS WORSE only (FR-A-077 text).
+- `substitution_rate` is INVALID calls over all call entries of the arm; `timeouts` counts
+  evidence rows whose `outcome` is `timeout`.
 """
+
+from __future__ import annotations
+
+import json
+import math
+import os
+import re
+import sys
+import tempfile
+from collections.abc import Iterable, Mapping, Sequence
+from datetime import datetime, timezone
+from fractions import Fraction
+from pathlib import Path
+from typing import Any, NoReturn
+
+from superclaude.cli.review.decide.eval import calls, cases, judge, leak, stats
+
+SCORES_SCHEMA = "decide-eval-scores/2"
+PRIVATE_SCHEMA = "decide-eval-scores-private/1"
+NOT_EQUIVALENCE_LINE = "Not an equivalence result; offloading is the owner's call."
+COVERAGE_LINE = "This outcome covers models served as requested"
+OUTCOMES = (
+    "BETTER",
+    "WORSE",
+    "NOT SHOWN WORSE",
+    "LEANS WORSE",
+    "NO VERDICT",
+    "UNINFORMATIVE",
+    "REFERENCE ONLY",  # an arm that gets no offload outcome (FR-A-047)
+)
+CALL_OUTCOMES = ("agree", "better", "worse", "equal", "unknown", "failed")
+_SUCCESS = ("agree", "better", "equal")
+_FAILURE = ("worse", "failed")
+
+# Real arm ids (requirements section 5.2; A0 to A4 are labels in reports only).
+BASELINE_ARM = "v0-t1b"
+STAND_IN_ARM = "v0-t3"
+REFERENCE_ARM = "panel-wonsol"
+# FR-A-079: (y, x, role, reading). Every other comparison is exploratory.
+PRE_REGISTERED: tuple[tuple[str, str, str, str | None], ...] = (
+    ("panel-small3", BASELINE_ARM, "primary", None),
+    ("panel-small2", BASELINE_ARM, "secondary", None),
+    ("panel-small3", STAND_IN_ARM, "secondary", None),
+    ("panel-small2", STAND_IN_ARM, "secondary", None),
+    (
+        STAND_IN_ARM,
+        BASELINE_ARM,
+        "secondary",
+        "panel-vs-model",
+    ),  # read beside A3 against A0
+)
+
+PLAN_DEFAULTS: dict[str, Any] = {
+    "bootstrap_seed": None,  # required: frozen in analysis-plan.md
+    "bootstrap_n": 10000,
+    "comparable_fraction": 0.9,  # FR-A-076
+    "unresolved_max": 0.10,  # FR-A-076
+    "equal_share_max": 0.5,  # FR-A-077
+    "min_valid_repeats": 2,  # FR-A-057
+    "min_comparable_pairs": 2,  # FR-A-076
+    "per_repeat_min_differing": 10,  # FR-A-073
+    "stability_range_flag": 0.20,  # FR-A-056
+}
+
+
+# ---------------------------------------------------------------- exits and small helpers
+
+
+def _die(code: str, message: str) -> NoReturn:
+    print(f"{code}: {message}", file=sys.stderr)
+    sys.exit(1)
+
+
+def _r(value: float | None) -> float | None:
+    return None if value is None else round(value, 6)
+
+
+def _interval(pair: tuple[float, float] | None) -> tuple[float | None, float | None]:
+    return (None, None) if pair is None else (_r(pair[0]), _r(pair[1]))
+
+
+def _mean(values: Sequence[float]) -> float | None:
+    return math.fsum(values) / len(values) if values else None
+
+
+def _mean_fn(values: list[float]) -> float:
+    return math.fsum(values) / len(values)
+
+
+def _frac(value: Any) -> Fraction:
+    return Fraction(str(value))
+
+
+def _write_json(path: Path, obj: Any) -> None:
+    path.parent.mkdir(parents=True, exist_ok=True)
+    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
+    try:
+        with os.fdopen(fd, "w", encoding="utf-8") as handle:
+            handle.write(
+                json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
+            )
+        os.replace(tmp, path)
+    except BaseException:
+        if os.path.exists(tmp):
+            os.unlink(tmp)
+        raise
+
+
+def _read_json(path: Path, code: str) -> Any:
+    try:
+        return cases.loads_strict(path.read_text(encoding="utf-8"))
+    except (OSError, cases.CaseError) as exc:
+        _die(code, f"cannot read {path.name}: {exc}")
+
+
+# ---------------------------------------------------------------- outcome texts
+
+
+def outcome_text(outcome: str) -> str:
+    """An outcome with the line that must always accompany it (FR-A-075)."""
+    if outcome not in OUTCOMES:
+        raise ValueError(f"not an outcome: {outcome}")
+    return f"{outcome}. {NOT_EQUIVALENCE_LINE}"
+
+
+def comparison_lines(comp: Mapping[str, Any]) -> list[str]:
+    """The interval and minimum-split lines of FR-A-075, then the outcome with its notes."""
+    total = comp["k_plus"] + comp["k_minus"]
+    if comp["cp_lo"] is None:
+        interval = "95 percent Clopper-Pearson interval for k+/(k+ + k-): not defined (k+ + k- = 0)"
+    else:
+        interval = (
+            "95 percent Clopper-Pearson interval for k+/(k+ + k-): "
+            f"{comp['cp_lo']:.3f} to {comp['cp_hi']:.3f}"
+        )
+    split = comp["min_split"]
+    if split is None:
+        floor = f"Smallest split that would reach p < 0.05 at k+ + k- = {total}: none (no split reaches it)"
+    else:
+        floor = f"Smallest split that would reach p < 0.05 at k+ + k- = {total}: {split[0]} to {split[1]}"
+    return [interval, floor, outcome_text(comp["outcome"]), COVERAGE_LINE]
+
+
+# ---------------------------------------------------------------- analysis plan
+
+
+def load_plan(path: str | os.PathLike[str]) -> dict[str, Any]:
+    """The thresholds and the bootstrap seed of `analysis-plan.md`: lines `key: value` (or
+    `key = value`, with optional list marks and backticks) for the keys of `PLAN_DEFAULTS`;
+    the first line for a key wins. Missing keys take the defaults; `bootstrap_seed` has none."""
+    try:
+        text = Path(path).read_text(encoding="utf-8")
+    except OSError as exc:
+        _die("E-NO-PLAN", f"cannot read the analysis plan: {exc}")
+    plan = dict(PLAN_DEFAULTS)
+    for key in PLAN_DEFAULTS:
+        match = re.search(
+            rf"(?m)^[\s>*+-]*`?{key}`?\s*[:=]\s*`?(-?\d+(?:\.\d+)?)`?", text
+        )
+        if match:
+            number = float(match[1])
+            plan[key] = (
+                int(number) if number.is_integer() and "." not in match[1] else number
+            )
+    return plan
+
+
+def _resolve_plan(study: Path, plan: Mapping[str, Any] | None) -> dict[str, Any]:
+    merged = dict(PLAN_DEFAULTS)
+    if plan is None:
+        merged = load_plan(study / "analysis-plan.md")
+    else:
+        merged.update(plan)
+    if not isinstance(merged.get("bootstrap_seed"), int):
+        _die("E-NO-PLAN", "the analysis plan names no integer bootstrap_seed")
+    return merged
+
+
+# ---------------------------------------------------------------- score-time guards (RV-10)
+
+
+def _score_files(
+    study: Path, public_dir: Path | None, pilot: bool
+) -> tuple[Path, Path]:
+    """(public scores file, private scores file) of a study."""
+    prefix = "pilot-" if pilot else ""
+    public = (public_dir or study) / "scores" / f"{prefix}scores.json"
+    private = study / "scores" / f"{prefix}scores-private.json"
+    return public, private
+
+
+def assert_not_scored(
+    study_dir: str | os.PathLike[str], public_dir: str | os.PathLike[str] | None = None
+) -> None:
+    """Exit 1 with `E-ALREADY-SCORED` when a scores file of either kind already exists (FR-A-084).
+
+    `scores.json` is written once; a change means a new study, never a second score.
+    """
+    study = Path(study_dir)
+    pub = Path(public_dir) if public_dir is not None else None
+    for pilot in (False, True):
+        for path in _score_files(study, pub, pilot):
+            if path.exists():
+                _die(
+                    "E-ALREADY-SCORED",
+                    f"{path.name} already exists; a change needs a new study id",
+                )
+
+
+def assert_no_open_calls(
+    study_dir: str | os.PathLike[str], manifest_freeze_root: str
+) -> dict[str, Any]:
+    """Read `run-state.json` and refuse (exit 1) when it is missing or invalid (`E-NO-RUN-STATE`,
+    `E-RUN-STATE`), carries another `freeze_root` (`E-FREEZE-ROOT`), or holds a call that is
+    pending or running or interrupted (`E-CALLS-OPEN`, FR-A-105). Returns the run state."""
+    try:
+        state = calls.read_run_state(Path(study_dir) / calls.RUN_STATE_FILE)
+    except calls.CallsError as exc:
+        _die(exc.code, str(exc))
+    if state["freeze_root"] != manifest_freeze_root:
+        _die(
+            "E-FREEZE-ROOT",
+            f"{calls.RUN_STATE_FILE} has a different freeze_root than the manifest",
+        )
+    blocked = calls.blocking_calls(state)
+    if blocked:
+        names = ", ".join(sorted(f"{e['call_id']} ({e['state']})" for e in blocked)[:5])
+        _die(
+            "E-CALLS-OPEN",
+            f"{len(blocked)} call(s) pending, running or interrupted: {names}",
+        )
+    return state
+
+
+def check_freeze_roots(
+    study_dir: str | os.PathLike[str], manifest_freeze_root: str
+) -> None:
+    """Exit 1 with `E-FREEZE-ROOT` when any `eval/complete.json` under `runs/` or any
+    `verdict.json` under `judgments/` is unreadable or has another `freeze_root` (FR-A-083)."""
+    study = Path(study_dir)
+    bad: list[str] = []
+    for pattern in ("runs/**/eval/complete.json", "judgments/**/verdict.json"):
+        for path in sorted(study.glob(pattern)):
+            try:
+                obj = json.loads(path.read_text(encoding="utf-8"))
+            except (OSError, json.JSONDecodeError):
+                obj = None
+            if not (
+                isinstance(obj, dict) and obj.get("freeze_root") == manifest_freeze_root
+            ):
+                bad.append(path.relative_to(study).as_posix())
+    if bad:
+        _die(
+            "E-FREEZE-ROOT",
+            f"{len(bad)} file(s) with a missing or different freeze_root: {bad[0]}",
+        )
+
+
+# ---------------------------------------------------------------- inputs
+
+
+def load_inputs(
+    study: Path,
+) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
+    """(public case by id, key by id). Key opener: scoring is the one stage that reads the
+    owner's answers, and only after the guards have passed."""
+    try:
+        publics = {c["case_id"]: c for c in cases.load_public_dir(study / "cases")}
+        keys = leak.load_study_keys(study)
+    except cases.CaseError as exc:
+        _die(exc.code, str(exc))
+    if not publics or set(publics) != set(keys):
+        _die("E-CASES", "the case files and the key files do not name the same cases")
+    for cid, key in keys.items():
+        ids = {o["id"] for o in publics[cid]["decision"]["options"]}
+        if key["human_option_id"] not in ids:
+            _die("E-CASES", f"{cid}: the owner's option is not one of the case options")
+    return publics, keys
+
+
+def _arm_ids(study: Path, arm_ids: Sequence[str] | None) -> list[str]:
+    if arm_ids:
+        return list(arm_ids)
+    arms_file = study / "arms.json"
+    if arms_file.is_file():
+        obj = _read_json(arms_file, "E-ARMS")
+        items = obj.get("arms") if isinstance(obj, dict) else obj
+        return [a["arm_id"] for a in items]
+    runs = study / "runs"
+    return sorted(p.name for p in runs.iterdir() if p.is_dir()) if runs.is_dir() else []
+
+
+def load_verdicts(study: Path) -> dict[tuple[str, str], dict[str, Any]]:
+    """The verdict cache: `{(case_id, pair_key): combined verdict}` from `judgments/` (FR-A-064).
+
+    A judge with one order folder counts the other as `unjudged`; a judge a pair lacks
+    entirely counts `unjudged` in both orders; more than two order folders are refused.
+    The combined dict is `judge.combine_judges` output plus `detail` (each order's verdict,
+    `decisive_factor` and `reason`, for the private file)."""
+    found: dict[tuple[str, str], dict[str, dict[str, dict[str, Any]]]] = {}
+    judges: set[str] = set()
+    for path in sorted((study / "judgments").glob("*/*/*/verdict.json")):
+        case_id, key, folder = path.parts[-4], path.parts[-3], path.parts[-2]
+        who, _, order = folder.rpartition("-")
+        if not who or not order:
+            _die("E-JUDGMENTS", f"judgment folder {folder} is not <judge>-<order>")
+        obj = _read_json(path, "E-JUDGMENTS")
+        verdict = obj.get("verdict") if isinstance(obj, dict) else None
+        found.setdefault((case_id, key), {}).setdefault(who, {})[order] = {
+            "order": order,
+            "verdict": verdict
+            if isinstance(verdict, str) and verdict
+            else judge.UNJUDGED,
+            "decisive_factor": obj.get("decisive_factor")
+            if isinstance(obj, dict)
+            else None,
+            "reason": obj.get("reason") if isinstance(obj, dict) else None,
+        }
+        judges.add(who)
+    cache: dict[tuple[str, str], dict[str, Any]] = {}
+    for pair, by_judge in found.items():
+        per_judge: dict[str, dict[str, Any]] = {}
+        detail: dict[str, list[dict[str, Any]]] = {}
+        for who in sorted(judges):
+            orders = [by_judge.get(who, {})[o] for o in sorted(by_judge.get(who, {}))]
+            if len(orders) > 2:
+                _die(
+                    "E-JUDGMENTS",
+                    f"{pair[0]}/{pair[1]}: judge {who} has more than two orders",
+                )
+            verdicts = [o["verdict"] for o in orders] + [judge.UNJUDGED] * (
+                2 - len(orders)
+            )
+            per_judge[who] = judge.combine_orders(verdicts[0], verdicts[1])
+            detail[who] = orders
+        combined = judge.combine_judges(per_judge)
+        combined["detail"] = detail
+        cache[pair] = combined
+    return cache
+
+
+# ---------------------------------------------------------------- one call (cell)
+
+
+def _cell_rows(base: Path) -> list[dict[str, Any]]:
+    rows: list[dict[str, Any]] = []
+    for path in [
+        base / "out" / "models.jsonl",
+        *sorted(base.glob("seats/*/out/models.jsonl")),
+    ]:
+        if path.is_file():
+            try:
+                rows.extend(calls.read_calls(path))
+            except calls.CallsError as exc:
+                _die(exc.code, str(exc))
+    return rows
+
+
+def _cell_result(base: Path) -> dict[str, Any] | None:
+    path = base / "out" / "result.json"
+    if not path.is_file():
+        return None
+    obj = _read_json(path, "E-RESULT")
+    rows = obj.get("decisions") if isinstance(obj, dict) else None
+    if not (isinstance(rows, list) and rows and isinstance(rows[0], dict)):
+        return None
+    return rows[0]
+
+
+def _sum(values: list[Any]) -> float | int | None:
+    return None if not values or any(v is None for v in values) else sum(values)
+
+
+def read_cell(
+    study: Path,
+    arm: str,
+    case: str,
+    repeat: int,
+    units: Mapping[str, Mapping[str, Any]] | None,
+) -> dict[str, Any]:
+    """One (arm, case, repeat) call: whether it is VALID, its result row and its cost.
+
+    VALID needs: run-state entries whose latest attempt of every unit is `complete-valid`; an
+    evidence row for each of those calls with proof `gateway` and status `served` (NFR-A-002:
+    no score from a call without gateway proof); and a result row. A failed row is VALID.
+    """
+    base = study / "runs" / arm / case / f"run-{repeat}"
+    rows = _cell_rows(base)
+    cell: dict[str, Any] = {
+        "valid": False,
+        "reason": None,
+        "failed": False,
+        "pick": None,
+        "rationale": None,
+        "tokens": None,
+        "seconds": None,
+        "timeouts": sum(1 for r in rows if r["outcome"] == "timeout"),
+    }
+    if not units:
+        cell["reason"] = "no call recorded"
+        return cell
+    for unit, entry in sorted(units.items()):
+        if entry["state"] != "complete-valid":
+            cell["reason"] = f"{unit} is {entry['state']}"
+            return cell
+    by_id = {r["call_id"]: r for r in rows}
+    used = []
+    for unit, entry in sorted(units.items()):
+        row = by_id.get(entry["call_id"])
+        if row is None:
+            cell["reason"] = f"no evidence row for {unit}"
+            return cell
+        if row["proof"] != "gateway" or row["status"] != "served":
+            cell["reason"] = f"no gateway proof for {unit}"
+            return cell
+        used.append(row)
+    result = _cell_result(base)
+    if result is None:
+        cell["reason"] = "no result row"
+        return cell
+    cell["valid"] = True
+    cell["failed"] = (
+        result.get("status") == "failed" or result.get("pick_option_id") is None
+    )
+    if not cell["failed"]:
+        cell["pick"] = {
+            "pick_option_id": result.get("pick_option_id"),
+            "pick_text": result.get("pick_text") or "",
+        }
+    cell["rationale"] = result.get("rationale")
+    cell["tokens"] = _sum(
+        [
+            None
+            if r["tokens_in"] is None or r["tokens_out"] is None
+            else r["tokens_in"] + r["tokens_out"]
+            for r in used
+        ]
+    )
+    cell["seconds"] = _sum([r["seconds"] for r in used])
+    return cell
+
+
+# ---------------------------------------------------------------- verdict lookups
+
+
+def _relative(combined: Mapping[str, Any] | None, first_id: str, second_id: str) -> str:
+    """`a` when the verdict favours the first side, `b` the second, `equal`, or `unknown`."""
+    if combined is None:
+        return "unknown"
+    verdict = combined["verdict"]
+    if verdict == first_id:
+        return "a"
+    if verdict == second_id:
+        return "b"
+    return "equal" if verdict == judge.EQUAL else "unknown"
+
+
+def _pair(
+    public: Mapping[str, Any],
+    pick_a: Mapping[str, Any],
+    pick_b: Mapping[str, Any],
+    verdicts: Mapping[tuple[str, str], Mapping[str, Any]],
+) -> tuple[str, str | None, Mapping[str, Any] | None]:
+    """(relative verdict, pair key, combined verdict) of two picks; `same` when both are the
+    same decision and `unknown` (key None) when a pick cannot be placed in a pair."""
+    try:
+        a, b = judge.resolve_sides(public, pick_a, pick_b)
+    except ValueError:
+        return "unknown", None, None
+    if a["id"] == b["id"]:
+        return "same", None, None
+    key = judge.pair_key(a["id"], b["id"])
+    combined = verdicts.get((public["case_id"], key))
+    return _relative(combined, a["id"], b["id"]), key, combined
+
+
+def call_outcome(
+    public: Mapping[str, Any],
+    human_option_id: str,
+    cell: Mapping[str, Any],
+    verdicts: Mapping[tuple[str, str], Mapping[str, Any]],
+) -> dict[str, Any]:
+    """FR-A-070: `failed` for a failed row; `agree` for the owner's option; otherwise the
+    cached verdict of (arm option, owner option) as better, worse, equal or unknown.
+    `unjudged` and `insufficient_evidence` are unknown, never equal."""
+    if cell["failed"]:
+        return {"outcome": "failed", "pair_key": None, "verdict": None}
+    owner = {"pick_option_id": human_option_id, "pick_text": ""}
+    if cell["pick"]["pick_option_id"] == human_option_id:
+        return {"outcome": "agree", "pair_key": None, "verdict": None}
+    rel, key, combined = _pair(public, cell["pick"], owner, verdicts)
+    outcome = {"a": "better", "b": "worse", "equal": "equal"}.get(rel, "unknown")
+    return {
+        "outcome": outcome,
+        "pair_key": key,
+        "verdict": None if combined is None else combined["verdict"],
+    }
+
+
+# ---------------------------------------------------------------- per-arm scores
+
+
+def _rate(k: int, n: int) -> dict[str, Any]:
+    lo, hi = _interval(stats.wilson(k, n))
+    return {"k": k, "n": n, "value": _r(k / n) if n else None, "lo": lo, "hi": hi}
+
+
+def _score_arm(
+    arm: str,
+    ctx: Mapping[str, Any],
+) -> tuple[dict[str, Any], list[dict[str, Any]]]:
+    plan, cells, publics, keys = ctx["plan"], ctx["cells"], ctx["publics"], ctx["keys"]
+    repeats = ctx["repeats"]
+    case_ids = ctx["case_ids"]
+    valid_cases: list[str] = []
+    rows: list[dict[str, Any]] = []
+    for cid in case_ids:
+        valid_cells = [
+            cells[(arm, cid, i)]
+            for i in range(1, repeats + 1)
+            if cells[(arm, cid, i)]["valid"]
+        ]
+        is_valid_case = len(valid_cells) >= plan["min_valid_repeats"]
+        if is_valid_case:
+            valid_cases.append(cid)
+        for i in range(1, repeats + 1):
+            cell = cells[(arm, cid, i)]
+            row = {
+                "arm_id": arm,
+                "case_id": cid,
+                "repeat": i,
+                "valid": cell["valid"],
+                "case_valid": is_valid_case,
+                "invalid_reason": cell["reason"],
+                "failed": cell["failed"],
+                "pick_option_id": None
+                if cell["pick"] is None
+                else cell["pick"]["pick_option_id"],
+                "rationale": cell["rationale"],
+                "tokens": cell["tokens"],
+                "seconds": cell["seconds"],
+                "outcome": None,
+                "pair_key": None,
+                "verdict": None,
+            }
+            if cell["valid"] and is_valid_case:
+                row.update(
+                    call_outcome(
+                        publics[cid],
+                        keys[cid]["human_option_id"],
+                        cell,
+                        ctx["verdicts"],
+                    )
+                )
+            rows.append(row)
+    scored = [r for r in rows if r["outcome"] is not None]
+
+    # Q (FR-A-071): per case, successes over its calls with a known outcome.
+    values: list[float] = []
+    lows: list[float] = []
+    highs: list[float] = []
+    for cid in valid_cases:
+        outs = [r["outcome"] for r in scored if r["case_id"] == cid]
+        succ = sum(o in _SUCCESS for o in outs)
+        known = sum(o in _SUCCESS + _FAILURE for o in outs)
+        unk = len(outs) - known
+        if known:
+            values.append(succ / known)
+        lows.append(succ / len(outs))
+        highs.append((succ + unk) / len(outs))
+    boot = stats.bootstrap(
+        values, _mean_fn, plan["bootstrap_seed"], plan["bootstrap_n"]
+    )
+    boot_lo, boot_hi = _interval(boot)
+    per_repeat_q = []
+    for i in range(1, repeats + 1):
+        outs = [r["outcome"] for r in scored if r["repeat"] == i]
+        per_repeat_q.append(
+            {
+                "repeat": i,
+                **_rate(
+                    sum(o in _SUCCESS for o in outs),
+                    sum(o in _SUCCESS + _FAILURE for o in outs),
+                ),
+            }
+        )
+    q = {
+        "value": _r(_mean(values)),
+        "boot_lo": boot_lo,
+        "boot_hi": boot_hi,
+        "unknown_lo": _r(_mean(lows)),
+        "unknown_hi": _r(_mean(highs)),
+        "per_repeat": per_repeat_q,
+    }
+
+    # Agreement (FR-A-072) and agreement with the removed recommendation.
+    per_repeat_agree = []
+    for i in range(1, repeats + 1):
+        outs = [r["outcome"] for r in scored if r["repeat"] == i]
+        per_repeat_agree.append({"repeat": i, **_rate(outs.count("agree"), len(outs))})
+    rec_cases = {c for c in valid_cases if keys[c]["had_recommendation"]}
+    rec_calls = [r for r in scored if r["case_id"] in rec_cases]
+    rec_hits = sum(
+        r["pick_option_id"] == keys[r["case_id"]]["agent_recommended_option_id"]
+        for r in rec_calls
+    )
+    agreement = {
+        "per_repeat": per_repeat_agree,
+        "mean": _r(
+            _mean([a["value"] for a in per_repeat_agree if a["value"] is not None])
+        ),
+        "with_recommendation": _rate(rec_hits, len(rec_calls)),
+    }
+
+    # Better, worse, equal, unknown over differing calls (FR-A-073).
+    def counts(subset: list[dict[str, Any]]) -> dict[str, Any]:
+        b, w, e, u = (
+            sum(r["outcome"] == k for r in subset)
+            for k in ("better", "worse", "equal", "unknown")
+        )
+        differing = b + w + e + u
+        out: dict[str, Any] = {
+            "b": b,
+            "w": w,
+            "e": e,
+            "u": u,
+            "differing": differing,
+            "rates": None,
+        }
+        if differing >= plan["per_repeat_min_differing"]:
+            out["rates"] = {
+                name: _rate(count, differing)
+                for name, count in (("b", b), ("w", w), ("e", e), ("u", u))
+            }
+        return out
+
+    pooled = counts(scored)
+    bwe = {
+        **{k: pooled[k] for k in ("b", "w", "e", "u", "differing")},
+        "per_repeat": [
+            {"repeat": i, **counts([r for r in scored if r["repeat"] == i])}
+            for i in range(1, repeats + 1)
+        ],
+    }
+
+    # Stability (FR-A-056; N1): valid cases only, valid repeats only.
+    agree_cases = 0
+    for cid in valid_cases:
+        picks = [r for r in rows if r["case_id"] == cid and r["valid"]]
+        tokens = {r["pick_option_id"] for r in picks}
+        agree_cases += not any(r["failed"] for r in picks) and len(tokens) == 1
+    rates = [a["value"] for a in per_repeat_agree if a["value"] is not None]
+    spread = _r(max(rates) - min(rates)) if len(rates) >= 2 else None
+    stability = {
+        "all_agree_share": _r(agree_cases / len(valid_cases)) if valid_cases else None,
+        "all_agree_cases": agree_cases,
+        "repeat_range": spread,
+        "repeat_min": _r(min(rates)) if rates else None,
+        "repeat_max": _r(max(rates)) if rates else None,
+        "range_exceeds_flag": spread is not None
+        and spread > plan["stability_range_flag"],
+    }
+
+    # Invalid, cost.
+    entries = [e for e in ctx["state"]["calls"] if e["arm_id"] == arm]
+    invalid_calls = sum(e["state"] == "complete-invalid" for e in entries)
+    timeouts = sum(
+        cells[(arm, c, i)]["timeouts"] for c in case_ids for i in range(1, repeats + 1)
+    )
+    case_tokens: list[float] = []
+    case_seconds: list[float] = []
+    for cid in valid_cases:
+        valid = [
+            cells[(arm, cid, i)]
+            for i in range(1, repeats + 1)
+            if cells[(arm, cid, i)]["valid"]
+        ]
+        for bucket, field in ((case_tokens, "tokens"), (case_seconds, "seconds")):
+            known = [c[field] for c in valid if c[field] is not None]
+            if known:
+                bucket.append(math.fsum(known) / len(known))
+
+    arm_scores = {
+        "arm_id": arm,
+        "valid_cases": len(valid_cases),
+        "q": q,
+        "agreement": agreement,
+        "bwe": bwe,
+        "failed": sum(r["outcome"] == "failed" for r in scored),
+        "invalid": {
+            "cases": len(case_ids) - len(valid_cases),
+            "calls": invalid_calls,
+            "substitution_rate": _r(invalid_calls / len(entries)) if entries else None,
+            "timeouts": timeouts,
+        },
+        "stability": stability,
+        "tokens_per_case": _r(_mean(case_tokens)),
+        "seconds_per_case": _r(_mean(case_seconds)),
+    }
+    return arm_scores, rows
+
+
+# ---------------------------------------------------------------- comparisons (FR-A-074 to FR-A-077)
+
+
+def ladder(k_plus: int, k_minus: int) -> str:
+    """The four plain outcomes of FR-A-075 from the exact two-sided sign test."""
+    if stats.sign_test(k_plus, k_minus) < stats.ALPHA:
+        return "BETTER" if k_plus > k_minus else "WORSE"
+    return "NOT SHOWN WORSE" if k_plus >= k_minus else "LEANS WORSE"
+
+
+def _informative(
+    outcome: str,
+    k_plus: int,
+    k_minus: int,
+    equal_share: float | None,
+    plan: Mapping[str, Any],
+) -> str:
+    """FR-A-077: NOT SHOWN WORSE and LEANS WORSE print as UNINFORMATIVE when no split of
+    k+ + k- can reach p < 0.05, or the combined equal share exceeds the frozen threshold."""
+    soft = outcome in ("NOT SHOWN WORSE", "LEANS WORSE")
+    flat = stats.min_split(k_plus + k_minus) is None
+    over = equal_share is not None and _frac(equal_share) > _frac(
+        plan["equal_share_max"]
+    )
+    return "UNINFORMATIVE" if soft and (flat or over) else outcome
+
+
+def _direct_pair(
+    public: Mapping[str, Any],
+    y: Mapping[str, Any],
+    x: Mapping[str, Any],
+    verdicts: Mapping[tuple[str, str], Mapping[str, Any]],
+) -> dict[str, Any]:
+    """FR-A-074: the score of one pair of repeats (None when unresolved) and its kind."""
+    if y["failed"] and x["failed"]:
+        return {"kind": "both-failed", "score": 0, "key": None, "verdict": None}
+    if x["failed"]:
+        return {"kind": "x-failed", "score": 1, "key": None, "verdict": None}
+    if y["failed"]:
+        return {"kind": "y-failed", "score": -1, "key": None, "verdict": None}
+    rel, key, combined = _pair(public, y["pick"], x["pick"], verdicts)
+    verdict = None if combined is None else combined["verdict"]
+    table = {
+        "same": ("same-pick", 0),
+        "a": ("y-better", 1),
+        "b": ("x-better", -1),
+        "equal": ("judged-equal", 0),
+    }
+    kind, score = table.get(rel, ("unresolved", None))
+    return {"kind": kind, "score": score, "key": key, "verdict": verdict}
+
+
+def _compare(
+    y: str, x: str, role: str, reading: str | None, ctx: Mapping[str, Any]
+) -> tuple[dict[str, Any], dict[str, Any]]:
+    plan, cells, repeats = ctx["plan"], ctx["cells"], ctx["repeats"]
+    n = len(ctx["case_ids"])
+    counts = {
+        k: 0
+        for k in (
+            "same-pick",
+            "judged-equal",
+            "both-failed",
+            "unresolved",
+            "x-failed",
+            "y-failed",
+            "y-better",
+            "x-better",
+        )
+    }
+    required: dict[tuple[str, str], str] = {}
+    case_scores: list[float] = []
+    non_comparable: list[dict[str, Any]] = []
+    detail: list[dict[str, Any]] = []
+    for cid in ctx["case_ids"]:
+        pairs = []
+        for i in range(1, repeats + 1):
+            cy, cx = cells[(y, cid, i)], cells[(x, cid, i)]
+            if not (cy["valid"] and cx["valid"]):
+                continue
+            res = _direct_pair(ctx["publics"][cid], cy, cx, ctx["verdicts"])
+            res["repeat"] = i
+            counts[res["kind"]] += 1
+            if res["kind"] in ("y-better", "x-better", "judged-equal", "unresolved"):
+                required[(cid, res["key"] or f"?{i}")] = (
+                    "equal"
+                    if res["kind"] == "judged-equal"
+                    else ("unresolved" if res["kind"] == "unresolved" else "decided")
+                )
+            pairs.append(res)
+        resolved = [p["score"] for p in pairs if p["score"] is not None]
+        comparable = len(resolved) >= plan["min_comparable_pairs"]
+        score = math.fsum(resolved) / len(resolved) if resolved else None
+        if comparable:
+            case_scores.append(score)
+        else:
+            non_comparable.append(
+                {
+                    "case_id": cid,
+                    "reason": (
+                        f"{len(resolved)} resolved pair(s) among {len(pairs)} repeat(s) valid in both arms; "
+                        f"{plan['min_comparable_pairs']} needed"
+                    ),
+                }
+            )
+        detail.append(
+            {
+                "case_id": cid,
+                "comparable": comparable,
+                "score": _r(score),
+                "pairs": pairs,
+            }
+        )
+    k_plus = sum(s > 0 for s in case_scores)
+    k_minus = sum(s < 0 for s in case_scores)
+    total = k_plus + k_minus
+    unresolved_pairs = sum(v == "unresolved" for v in required.values())
+    unresolved_share = unresolved_pairs / len(required) if required else 0.0
+    equal_share = (
+        sum(v == "equal" for v in required.values()) / len(required)
+        if required
+        else None
+    )
+    cp_lo, cp_hi = _interval(stats.clopper_pearson(k_plus, total))
+    boot_lo, boot_hi = _interval(
+        stats.bootstrap(
+            case_scores, _mean_fn, plan["bootstrap_seed"], plan["bootstrap_n"]
+        )
+    )
+    split = stats.min_split(total)
+
+    needed = math.ceil(
+        _frac(plan["comparable_fraction"]) * n
+    )  # exact: Fraction, not float
+    reasons = []
+    if len(case_scores) < needed:
+        reasons.append(f"{len(case_scores)} comparable cases, fewer than {needed}")
+    if len(required) and _frac(unresolved_pairs) > _frac(plan["unresolved_max"]) * len(
+        required
+    ):
+        reasons.append(
+            f"{unresolved_pairs} of {len(required)} required pairs unresolved"
+        )
+    if not ctx["calibration_passed"]:
+        reasons.append("judge calibration failed")
+    if not ctx["isolation_ok"]:
+        reasons.append("isolation failed")
+    if y == REFERENCE_ARM:
+        outcome = "REFERENCE ONLY"
+    elif reasons:
+        outcome = "NO VERDICT"
+    else:
+        outcome = _informative(
+            ladder(k_plus, k_minus), k_plus, k_minus, equal_share, plan
+        )
+
+    def worst(kp: int, km: int) -> dict[str, Any]:
+        return {
+            "k_plus": kp,
+            "k_minus": km,
+            "p_sign": _r(stats.sign_test(kp, km)),
+            "outcome": _informative(ladder(kp, km), kp, km, equal_share, plan),
+        }
+
+    m = len(non_comparable)
+    comp: dict[str, Any] = {
+        "y": y,
+        "x": x,
+        "role": role,
+        "reading": reading,
+        "k_plus": k_plus,
+        "k_minus": k_minus,
+        "p_sign": _r(stats.sign_test(k_plus, k_minus)),
+        "cp_lo": cp_lo,
+        "cp_hi": cp_hi,
+        "min_split": None if split is None else list(split),
+        "mean_direct": {
+            "value": _r(_mean(case_scores)),
+            "boot_lo": boot_lo,
+            "boot_hi": boot_hi,
+        },
+        "same_pick_ties": counts["same-pick"],
+        "judged_equal_ties": counts["judged-equal"],
+        "both_failed_ties": counts["both-failed"],
+        "unresolved_pairs": unresolved_pairs,
+        "required_pairs": len(required),
+        "comparable": len(case_scores),
+        "comparable_needed": needed,
+        "non_comparable": non_comparable,
+        "unresolved_share": _r(unresolved_share),
+        "equal_share": _r(equal_share),
+        "worst_case": {
+            "as_k_minus": worst(k_plus, k_minus + m),
+            "as_k_plus": worst(k_plus + m, k_minus),
+        },
+        "no_verdict_reasons": reasons,
+        "outcome": outcome,
+        "outcome_text": outcome_text(outcome),
+        "coverage_line": COVERAGE_LINE,
+    }
+    comp["lines"] = comparison_lines(comp)
+    return comp, {"y": y, "x": x, "cases": detail}
+
+
+# ---------------------------------------------------------------- judges block
+
+
+def _judges_block(
+    verdicts: Mapping[tuple[str, str], Mapping[str, Any]],
+) -> dict[str, Any]:
+    names = sorted({j for v in verdicts.values() for j in v["per_judge"]})
+    total = len(verdicts)
+    block: dict[str, Any] = {}
+    for who in names:
+        seen = [v["per_judge"][who] for v in verdicts.values()]
+        known = [
+            r for r in seen if r["verdict"] not in (judge.INSUFFICIENT, judge.UNJUDGED)
+        ]
+        block[who] = {
+            "flip_rate": _r(sum(r["order_sensitive"] for r in known) / len(known))
+            if known
+            else None,
+            "equal_share": _r(
+                sum(r["verdict"] == judge.EQUAL for r in seen) / len(seen)
+            )
+            if seen
+            else None,
+        }
+    block["split_rate"] = (
+        _r(sum(v["judges_split"] for v in verdicts.values()) / total) if total else None
+    )
+    block["combined_equal_share"] = (
+        _r(sum(v["verdict"] == judge.EQUAL for v in verdicts.values()) / total)
+        if total
+        else None
+    )
+    return block
+
+
+# ---------------------------------------------------------------- the entry
+
+
+def _later_reversed(
+    arm: str, rows: Sequence[Mapping[str, Any]], keys: Mapping[str, Mapping[str, Any]]
+) -> dict[str, Any]:
+    picked = [
+        r
+        for r in rows
+        if r["outcome"] is not None and keys[r["case_id"]]["later_reversed"]
+    ]
+    out: dict[str, Any] = {
+        k: sum(r["outcome"] == k for r in picked) for k in CALL_OUTCOMES
+    }
+    known = sum(out[k] for k in _SUCCESS + _FAILURE)
+    out.update(
+        cases=sorted({r["case_id"] for r in picked}),
+        calls=len(picked),
+        q=_r(sum(out[k] for k in _SUCCESS) / known) if known else None,
+    )
+    return out
+
+
+def score_study(
+    study_dir: str | os.PathLike[str],
+    manifest_freeze_root: str,
+    *,
+    calibration_passed: bool,
+    isolation_ok: bool,
+    public_dir: str | os.PathLike[str] | None = None,
+    plan: Mapping[str, Any] | None = None,
+    arm_ids: Sequence[str] | None = None,
+    extra_comparisons: Iterable[tuple[str, str]] = (),
+    now: str | None = None,
+) -> dict[str, Any]:
+    """Score a finished study once and write `scores-private.json` and `scores.json`.
+
+    The caller (the CLI entry) has already run `verify` and passes its manifest `freeze_root`
+    and the calibration and isolation results it holds. Returns the public scores dict.
+    `extra_comparisons` are `(y, x)` pairs labelled exploratory (FR-A-079).
+    """
+    study = Path(study_dir)
+    pub_dir = Path(public_dir) if public_dir is not None else None
+    leak.assert_private_root(study)
+    study_cfg = _read_json(study / "study.json", "E-NO-STUDY")
+    pilot = bool(study_cfg.get("pilot"))
+    assert_not_scored(study, pub_dir)
+    the_plan = _resolve_plan(study, plan)
+    state = assert_no_open_calls(study, manifest_freeze_root)
+    check_freeze_roots(study, manifest_freeze_root)
+
+    publics, keys = load_inputs(study)
+    case_ids = sorted(publics)
+    repeats = int(study_cfg.get("repeats", 3))
+    arms = _arm_ids(study, arm_ids)
+    units = calls.effective_units(state)
+    cells = {
+        (arm, cid, i): read_cell(study, arm, cid, i, units.get((arm, cid, i)))
+        for arm in arms
+        for cid in case_ids
+        for i in range(1, repeats + 1)
+    }
+    ctx = {
+        "plan": the_plan,
+        "cells": cells,
+        "publics": publics,
+        "keys": keys,
+        "verdicts": load_verdicts(study),
+        "repeats": repeats,
+        "case_ids": case_ids,
+        "state": state,
+        "calibration_passed": bool(calibration_passed),
+        "isolation_ok": bool(isolation_ok),
+    }
+
+    arm_scores, all_rows = [], []
+    for arm in arms:
+        scores, rows = _score_arm(arm, ctx)
+        arm_scores.append(scores)
+        all_rows.extend(rows)
+
+    wanted = [
+        (y, x, role, reading)
+        for y, x, role, reading in PRE_REGISTERED
+        if y in arms and x in arms
+    ]
+    wanted += [
+        (y, x, "exploratory", None)
+        for y, x in extra_comparisons
+        if y in arms and x in arms
+    ]
+    comparisons, details = [], []
+    for y, x, role, reading in wanted:
+        comp, detail = _compare(y, x, role, reading, ctx)
+        comparisons.append(comp)
+        details.append(detail)
+
+    scored_at = now or datetime.now(timezone.utc).strftime(cases.TIME_FORMAT)
+    study_id = study_cfg.get("study_id")
+    public = {
+        "schema": SCORES_SCHEMA,
+        "study_id": study_id,
+        "freeze_root": manifest_freeze_root,
+        "scored_at": scored_at,
+        "pilot": pilot,
+        "n": len(case_ids),
+        "E": study_cfg.get("E"),
+        "gates": {
+            "calibration_passed": bool(calibration_passed),
+            "isolation_ok": bool(isolation_ok),
+        },
+        "arms": arm_scores,
+        "comparisons": comparisons,
+        "judges": _judges_block(ctx["verdicts"]),
+    }
+    private = {
+        "schema": PRIVATE_SCHEMA,
+        "study_id": study_id,
+        "freeze_root": manifest_freeze_root,
+        "scored_at": scored_at,
+        "cases": {
+            cid: {
+                "human_option_id": keys[cid]["human_option_id"],
+                "agent_recommended_option_id": keys[cid]["agent_recommended_option_id"],
+                "had_recommendation": keys[cid]["had_recommendation"],
+                "later_reversed": keys[cid]["later_reversed"],
+            }
+            for cid in case_ids
+        },
+        "rows": all_rows,
+        "verdicts": [
+            {
+                "case_id": c,
+                "pair_key": k,
+                **{
+                    f: v[f]
+                    for f in ("verdict", "order_sensitive", "judges_split", "detail")
+                },
+                "per_judge": {j: dict(r) for j, r in v["per_judge"].items()},
+            }
+            for (c, k), v in sorted(ctx["verdicts"].items())
+        ],
+        "later_reversed": {
+            a: _later_reversed(a, [r for r in all_rows if r["arm_id"] == a], keys)
+            for a in arms
+        },
+        "recommendation": {
+            "cases_with_recommendation": sum(
+                k["had_recommendation"] for k in keys.values()
+            ),
+            "owner_followed": sum(
+                k["had_recommendation"]
+                and k["human_option_id"] == k["agent_recommended_option_id"]
+                for k in keys.values()
+            ),
+            "arms": {
+                a["arm_id"]: a["agreement"]["with_recommendation"] for a in arm_scores
+            },
+        },
+        "comparison_detail": details,
+    }
+    public_path, private_path = _score_files(study, pub_dir, pilot)
+    _write_json(private_path, private)
+    _write_json(public_path, public)
+    return public
diff --git a/tests/review/decide/eval/fixtures/synthetic_study.py b/tests/review/decide/eval/fixtures/synthetic_study.py
new file mode 100644
index 000000000..505517f6f
--- /dev/null
+++ b/tests/review/decide/eval/fixtures/synthetic_study.py
@@ -0,0 +1,259 @@
+"""Builder of a synthetic study folder for the score tests (Task 9).
+
+Everything here is invented: case ids, option texts, owner words, picks, rationales and
+verdict reasons. No owner text, no real model output. Not a test module (pytest does not
+collect it); tests add this folder to `sys.path` and import it.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import json
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.review.decide.eval import calls, cases
+
+FREEZE_ROOT = "freeze-root-synthetic-0001"
+OPTIONS = ["Use the small queue.", "Use the large queue.", "Drop the queue."]
+PLAN = {"bootstrap_seed": 917, "bootstrap_n": 200}
+T0 = "2026-01-01T00:00:00Z"
+
+
+def write_json(path: Path, obj: Any) -> None:
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(json.dumps(obj), encoding="utf-8")
+
+
+def case_id(n: int) -> str:
+    return f"c{n:02d}"
+
+
+def write_case(
+    root: Path,
+    cid: str,
+    *,
+    human: str = "o3",
+    recommended: str | None = None,
+    later_reversed: bool = False,
+    n_options: int = 3,
+) -> None:
+    """One public case file with its excerpt text, plus its key file."""
+    text = f"Synthetic fact for {cid}: the queue holds 100 items."
+    path = root / "excerpts" / cid / "x01.txt"
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text, encoding="utf-8")
+    excerpt = {
+        "id": "x01",
+        "kind": "file",
+        "origin_ref": "notes.txt@abc1234",
+        "source_at": T0,
+        "text_file": str(path),
+        "sha256": hashlib.sha256(text.encode()).hexdigest(),
+    }
+    options = [
+        {"id": f"o{i}", "text": f"{OPTIONS[(i - 1) % 3]} (variant {i})"}
+        for i in range(1, n_options + 1)
+    ]
+    public = {
+        "schema": cases.CASE_SCHEMA,
+        "case_id": cid,
+        "cutoff_at": "2026-02-01T00:00:00Z",
+        "strata": {
+            "option_count": n_options,
+            "binary": n_options == 2,
+            "override": False,
+            "domain": "tooling",
+            "week": "2026-W05",
+        },
+        "decision": {
+            "id": "d1",
+            "title": "Queue size",
+            "question": "How large should the queue be?",
+            "options": options,
+            "source_refs": [],
+            "context": cases.render_context([{**excerpt, "text": text}]),
+        },
+        "excerpts": [excerpt],
+        "recommendation_stripped": True,
+    }
+    write_json(root / "cases" / f"{cid}.public.json", public)
+    key = {
+        "schema": cases.KEY_SCHEMA,
+        "case_id": cid,
+        "human_option_id": human,
+        "owner_words": "Synthetic invented owner words for the tests only.",
+        "owner_words_ref": {"kind": "comment", "ref": "synthetic-1", "at": T0},
+        "agent_recommended_option_id": recommended,
+        "had_recommendation": recommended is not None,
+        "later_reversed": later_reversed,
+        "later_answer_ref": None,
+    }
+    write_json(root / "keys" / f"{cid}.key.json", key)
+
+
+def write_cell(
+    root: Path,
+    arm: str,
+    cid: str,
+    rep: int,
+    *,
+    pick: str | None = "o1",
+    failed: bool = False,
+    state: str = "complete-valid",
+    proof: str = "gateway",
+    status: str = "served",
+    freeze_root: str = FREEZE_ROOT,
+    tokens: tuple[int | None, int | None] = (100, 20),
+    seconds: float | None = 2.0,
+    outcome: str = "ok",
+    units: tuple[str, ...] = ("v0",),
+) -> list[dict[str, Any]]:
+    """One (arm, case, repeat) folder; returns its run-state entries."""
+    base = root / "runs" / arm / cid / f"run-{rep}"
+    row = {
+        "id": "d1",
+        "status": "failed" if failed else "ok",
+        "pick_option_id": None if failed else pick,
+        "pick_text": "" if failed else f"text of {pick}",
+        "rationale": "null pick"
+        if failed
+        else f"Synthetic rationale {arm} {cid} r{rep}.",
+    }
+    write_json(
+        base / "out" / "result.json", {"schema": "decide-result/1", "decisions": [row]}
+    )
+    entries = []
+    lines = []
+    for unit in units:
+        call_id = f"{arm}-{cid}-r{rep}-{unit}-a1"
+        entries.append(
+            {
+                "call_id": call_id,
+                "arm_id": arm,
+                "case_id": cid,
+                "repeat": rep,
+                "unit": unit,
+                "attempt": 1,
+                "state": state,
+                "updated_at": T0,
+            }
+        )
+        lines.append(
+            json.dumps(
+                {
+                    "run_id": f"run-{arm}-{cid}-r{rep}",
+                    "config": "v0",
+                    "role": "v0",
+                    "call_id": call_id,
+                    "requested_model": "model-a",
+                    "launched_model": "model-a",
+                    "served_model": "model-a",
+                    "proof": proof,
+                    "status": status,
+                    "effort": "high",
+                    "proxy_slot": 1,
+                    "seconds": seconds,
+                    "tokens_in": tokens[0],
+                    "tokens_out": tokens[1],
+                    "outcome": outcome,
+                    "evidence_ref": str(base / "eval"),
+                }
+            )
+        )
+    (base / "out" / "models.jsonl").write_text(
+        "\n".join(lines) + "\n", encoding="utf-8"
+    )
+    write_json(
+        base / "eval" / "complete.json", {"freeze_root": freeze_root, "complete": True}
+    )
+    return entries
+
+
+def write_verdict(
+    root: Path,
+    cid: str,
+    pair_key: str,
+    by_judge: dict[str, tuple[str, str]],
+    freeze_root: str = FREEZE_ROOT,
+) -> None:
+    """Verdict folders of one pair: `{judge: (verdict in order 1, verdict in order 2)}`."""
+    for judge_id, verdicts in by_judge.items():
+        for order, verdict in zip(("1", "2"), verdicts, strict=True):
+            write_json(
+                root
+                / "judgments"
+                / cid
+                / pair_key
+                / f"{judge_id}-{order}"
+                / "verdict.json",
+                {
+                    "freeze_root": freeze_root,
+                    "verdict": verdict,
+                    "decisive_factor": f"synthetic factor {judge_id}",
+                    "reason": f"Synthetic reason {judge_id} {order}.",
+                },
+            )
+
+
+def agree(verdict: str) -> dict[str, tuple[str, str]]:
+    """Both judges, both orders, the same verdict."""
+    return {"J1": (verdict, verdict), "J2": (verdict, verdict)}
+
+
+def make_study(
+    root: Path,
+    *,
+    n_cases: int,
+    picks: dict[tuple[str, int, int], str | None],
+    arms: tuple[str, ...] = ("v0-t1b", "panel-small3"),
+    human: str | dict[int, str] = "o3",
+    verdicts: dict[tuple[int, str], dict[str, tuple[str, str]]] | None = None,
+    cell_options: dict[tuple[str, int, int], dict[str, Any]] | None = None,
+    recommended: dict[int, str] | None = None,
+    reversed_cases: tuple[int, ...] = (),
+    extra_state: list[dict[str, Any]] | None = None,
+    repeats: int = 3,
+    pilot: bool = False,
+    freeze_root: str = FREEZE_ROOT,
+    plan_file: bool = False,
+) -> Path:
+    """Build a whole study folder under `root` and return it.
+
+    `picks[(arm, case number, repeat)]` is the option id an arm picked (default `o1`);
+    `cell_options` overrides `write_cell` arguments per cell (failed, state, proof, ...);
+    `verdicts[(case number, pair key)]` is a `write_verdict` mapping.
+    """
+    root.mkdir(parents=True, exist_ok=True)
+    write_json(
+        root / "study.json",
+        {"study_id": "synthetic-s1", "repeats": repeats, "pilot": pilot, "E": n_cases},
+    )
+    for n in range(1, n_cases + 1):
+        write_case(
+            root,
+            case_id(n),
+            human=human[n] if isinstance(human, dict) else human,
+            recommended=(recommended or {}).get(n),
+            later_reversed=n in reversed_cases,
+        )
+    state = calls.new_run_state("synthetic-s1", freeze_root)
+    for arm in arms:
+        for n in range(1, n_cases + 1):
+            for rep in range(1, repeats + 1):
+                opts = (cell_options or {}).get((arm, n, rep), {})
+                pick = picks.get((arm, n, rep), "o1")
+                opts = {"freeze_root": freeze_root, **opts}
+                for entry in write_cell(root, arm, case_id(n), rep, pick=pick, **opts):
+                    calls.record_call(state, entry)
+    for entry in extra_state or []:
+        calls.record_call(state, entry)
+    calls.write_run_state(root / calls.RUN_STATE_FILE, state)
+    for (n, key), by_judge in (verdicts or {}).items():
+        write_verdict(root, case_id(n), key, by_judge, freeze_root)
+    if plan_file:
+        (root / "analysis-plan.md").write_text(
+            "# Plan\n\n- `bootstrap_seed`: 917\n- bootstrap_n: 200\n- `comparable_fraction`: 0.9\n",
+            encoding="utf-8",
+        )
+    return root
diff --git a/tests/review/decide/eval/test_calls.py b/tests/review/decide/eval/test_calls.py
new file mode 100644
index 000000000..85154770b
--- /dev/null
+++ b/tests/review/decide/eval/test_calls.py
@@ -0,0 +1,276 @@
+"""Tests for the call readers and the run-state file (Task 9). All data is invented."""
+
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review import telemetry
+from superclaude.cli.review.decide.eval import calls
+
+
+def row(call_id="call-1", **over):
+    base = {
+        "run_id": "run-1",
+        "config": "v0",
+        "role": "v0",
+        "call_id": call_id,
+        "requested_model": "model-a",
+        "launched_model": "model-a",
+        "served_model": "model-a",
+        "proof": "gateway",
+        "status": "served",
+        "effort": "high",
+        "proxy_slot": 1,
+        "seconds": 3.5,
+        "tokens_in": 10,
+        "tokens_out": 5,
+        "outcome": "ok",
+        "evidence_ref": "/tmp/synthetic/evidence",
+    }
+    base.update(over)
+    return base
+
+
+def telemetry_record(**over):
+    rec = {
+        "schema_version": "review-telemetry/1",
+        "kind": "reviewer_run",
+        "record_id": "rec-1",
+        "run_id": "run-t",
+        "model": {"resolved": "model-b", "launch": "model-b-launch", "observed": None},
+        "cost": {
+            "tokens_in": 7,
+            "tokens_cache_read": 0,
+            "tokens_cache_write": 0,
+            "tokens_out": 3,
+            "wall_s": 1.25,
+        },
+        "call_evidence": {
+            "served_model": "model-b",
+            "proof": "gateway",
+            "status": "served",
+        },
+    }
+    rec.update(over)
+    return rec
+
+
+def write_lines(path: Path, objs) -> Path:
+    path.write_text("\n".join(json.dumps(o) for o in objs) + "\n", encoding="utf-8")
+    return path
+
+
+# ---------------------------------------------------------------- models.jsonl
+
+
+def test_read_calls_reads_the_fr_a_017_row_form(tmp_path):
+    path = write_lines(
+        tmp_path / "models.jsonl", [row("c1"), row("c2", role="chair", tokens_in=None)]
+    )
+    got = calls.read_calls(path)
+    assert [r["call_id"] for r in got] == ["c1", "c2"]
+    assert all(set(calls.ROW_FIELDS) <= set(r) for r in got)
+    assert got[0]["form"] == "models.jsonl"
+    assert got[1]["tokens_in"] is None
+
+
+def test_read_calls_reads_review_telemetry_records_with_call_evidence(tmp_path):
+    path = write_lines(tmp_path / "models.jsonl", [telemetry_record()])
+    (got,) = calls.read_calls(path)
+    assert got["form"] == "review-telemetry/1"
+    assert (got["call_id"], got["requested_model"], got["launched_model"]) == (
+        "rec-1",
+        "model-b",
+        "model-b-launch",
+    )
+    assert (got["served_model"], got["proof"], got["status"]) == (
+        "model-b",
+        "gateway",
+        "served",
+    )
+    assert (got["seconds"], got["tokens_in"], got["tokens_out"]) == (1.25, 7, 3)
+    assert set(calls.ROW_FIELDS) <= set(got) and got["effort"] is None
+
+
+def test_read_calls_reads_both_forms_in_one_file_and_skips_records_without_evidence(
+    tmp_path,
+):
+    bare = telemetry_record(record_id="rec-2")
+    del bare["call_evidence"]
+    path = write_lines(tmp_path / "m.jsonl", [row("c1"), telemetry_record(), bare])
+    assert [r["call_id"] for r in calls.read_calls(path)] == ["c1", "rec-1"]
+
+
+def test_read_calls_ignores_blank_lines(tmp_path):
+    path = tmp_path / "m.jsonl"
+    path.write_text(json.dumps(row()) + "\n\n   \n", encoding="utf-8")
+    assert len(calls.read_calls(path)) == 1
+
+
+@pytest.mark.parametrize(
+    "bad",
+    [
+        {k: v for k, v in row().items() if k != "served_model"},
+        row(proof="alias"),
+        row(status="ok"),
+        row(role="judge2"),
+        row(tokens_out=-1),
+        row(seconds="fast"),
+        row(call_id=""),
+    ],
+)
+def test_read_calls_refuses_a_bad_row(tmp_path, bad):
+    path = write_lines(tmp_path / "m.jsonl", [bad])
+    with pytest.raises(calls.CallsError) as err:
+        calls.read_calls(path)
+    assert err.value.code == "E-CALLS-ROW"
+
+
+def test_read_calls_refuses_bad_json_and_a_missing_file(tmp_path):
+    path = tmp_path / "m.jsonl"
+    path.write_text("{not json}\n", encoding="utf-8")
+    with pytest.raises(calls.CallsError):
+        calls.read_calls(path)
+    with pytest.raises(calls.CallsError) as err:
+        calls.read_calls(tmp_path / "missing.jsonl")
+    assert err.value.code == "E-CALLS-READ"
+
+
+def test_telemetry_call_evidence_with_a_bad_status_is_refused(tmp_path):
+    rec = telemetry_record(
+        call_evidence={"served_model": "m", "proof": "gateway", "status": "fine"}
+    )
+    with pytest.raises(calls.CallsError):
+        calls.read_calls(write_lines(tmp_path / "m.jsonl", [rec]))
+
+
+def test_evidence_values_match_the_telemetry_module():
+    assert calls.PROOFS == telemetry.EVIDENCE_PROOFS
+    assert calls.STATUSES == telemetry.EVIDENCE_STATUSES
+    assert calls.TELEMETRY_SCHEMA == telemetry.SCHEMA_VERSION
+
+
+# ---------------------------------------------------------------- run-state file
+
+
+def entry(
+    call_id,
+    state="complete-valid",
+    unit="v0",
+    attempt=1,
+    arm="a1",
+    case="c01",
+    repeat=1,
+):
+    return {
+        "call_id": call_id,
+        "arm_id": arm,
+        "case_id": case,
+        "repeat": repeat,
+        "unit": unit,
+        "attempt": attempt,
+        "state": state,
+        "updated_at": "2026-01-01T00:00:00Z",
+    }
+
+
+def test_run_state_round_trips_and_is_written_atomically(tmp_path):
+    state = calls.new_run_state("s1", "root-1")
+    calls.record_call(state, entry("x1", "pending"))
+    calls.record_call(
+        state, entry("x1", "running")
+    )  # same call id: replaced, not added
+    calls.record_call(state, entry("x2", "complete-valid", unit="chair"))
+    path = tmp_path / "sub" / calls.RUN_STATE_FILE
+    calls.write_run_state(path, state)
+    back = calls.read_run_state(path)
+    assert (
+        back == state
+        and len(back["calls"]) == 2
+        and back["calls"][0]["state"] == "running"
+    )
+    assert not list(path.parent.glob("*.tmp"))
+    assert back["freeze_root"] == "root-1"
+
+
+def test_run_state_states_are_the_five_named_ones():
+    assert calls.CALL_STATES == (
+        "pending",
+        "running",
+        "complete-valid",
+        "complete-invalid",
+        "interrupted",
+    )
+
+
+def test_missing_run_state_file_is_refused(tmp_path):
+    with pytest.raises(calls.CallsError) as err:
+        calls.read_run_state(tmp_path / "run-state.json")
+    assert err.value.code == "E-NO-RUN-STATE"
+
+
+@pytest.mark.parametrize(
+    "mutate",
+    [
+        lambda s: s.update(schema="other/1"),
+        lambda s: s.update(freeze_root=""),
+        lambda s: s["calls"].append(entry("y1", state="done")),
+        lambda s: s["calls"].append({"call_id": "y2"}),
+        lambda s: s["calls"].append(entry("x1")),  # duplicate call id
+        lambda s: s["calls"].append(entry("y3", attempt=0)),
+        lambda s: s.update(calls="none"),
+    ],
+)
+def test_invalid_run_state_is_refused(tmp_path, mutate):
+    state = calls.new_run_state("s1", "root-1")
+    state["calls"].append(entry("x1"))
+    mutate(state)
+    path = tmp_path / "run-state.json"
+    path.write_text(json.dumps(state), encoding="utf-8")
+    with pytest.raises(calls.CallsError) as err:
+        calls.read_run_state(path)
+    assert err.value.code == "E-RUN-STATE"
+    with pytest.raises(calls.CallsError):
+        calls.write_run_state(tmp_path / "other.json", state)
+
+
+def test_effective_units_take_the_highest_attempt():
+    state = calls.new_run_state("s1", "r")
+    calls.record_call(state, entry("a1", "complete-invalid", attempt=1))
+    calls.record_call(state, entry("a2", "complete-valid", attempt=2))
+    calls.record_call(state, entry("s1", "complete-valid", unit="seat-1"))
+    cells = calls.effective_units(state)
+    units = cells[("a1", "c01", 1)]
+    assert units["v0"]["call_id"] == "a2" and units["seat-1"]["call_id"] == "s1"
+
+
+@pytest.mark.parametrize("state_name", ["pending", "running", "interrupted"])
+def test_open_states_block(state_name):
+    state = calls.new_run_state("s1", "r")
+    calls.record_call(state, entry("a1", state_name))
+    assert [e["call_id"] for e in calls.blocking_calls(state)] == ["a1"]
+
+
+@pytest.mark.parametrize("state_name", ["complete-valid", "complete-invalid"])
+def test_finished_states_do_not_block(state_name):
+    state = calls.new_run_state("s1", "r")
+    calls.record_call(state, entry("a1", state_name))
+    assert calls.blocking_calls(state) == []
+
+
+def test_an_interrupted_call_superseded_by_a_retry_does_not_block_but_a_running_one_always_does():
+    state = calls.new_run_state("s1", "r")
+    calls.record_call(state, entry("a1", "interrupted", attempt=1))
+    calls.record_call(state, entry("a2", "complete-valid", attempt=2))
+    assert calls.blocking_calls(state) == []
+    calls.record_call(state, entry("a3", "running", attempt=3))
+    assert [e["call_id"] for e in calls.blocking_calls(state)] == ["a3"]
+    stale = calls.new_run_state("s1", "r")
+    calls.record_call(stale, entry("b1", "running", attempt=1))
+    calls.record_call(stale, entry("b2", "complete-valid", attempt=2))
+    assert [e["call_id"] for e in calls.blocking_calls(stale)] == [
+        "b1"
+    ]  # any open entry blocks
diff --git a/tests/review/decide/eval/test_score.py b/tests/review/decide/eval/test_score.py
new file mode 100644
index 000000000..9e1d41323
--- /dev/null
+++ b/tests/review/decide/eval/test_score.py
@@ -0,0 +1,885 @@
+"""Tests for the score computation (Task 9). Every study here is synthetic: invented case
+ids, option texts, picks, rationales and judge reasons; no owner text."""
+
+from __future__ import annotations
+
+import ast
+import json
+import sys
+from pathlib import Path
+
+import pytest
+
+sys.path.insert(0, str(Path(__file__).resolve().parent / "fixtures"))
+
+import synthetic_study as syn  # noqa: E402
+
+from superclaude.cli.review.decide.eval import judge, score, stats  # noqa: E402
+
+NOW = "2026-02-02T00:00:00Z"
+Y, X = "panel-small3", "v0-t1b"
+
+
+def run_score(root: Path, **over):
+    kw = {
+        "calibration_passed": True,
+        "isolation_ok": True,
+        "plan": syn.PLAN,
+        "now": NOW,
+    }
+    kw.update(over)
+    return score.score_study(root, syn.FREEZE_ROOT, **kw)
+
+
+def arm_of(scores, arm_id):
+    (found,) = [a for a in scores["arms"] if a["arm_id"] == arm_id]
+    return found
+
+
+def comp_of(scores, y=Y, x=X):
+    (found,) = [c for c in scores["comparisons"] if (c["y"], c["x"]) == (y, x)]
+    return found
+
+
+def r6(value):
+    return round(value, 6)
+
+
+def kinds_study(root: Path, kinds: list[str], *, cell_options=None, **kw) -> Path:
+    """Arm Y against baseline X over one case per entry of `kinds`, three repeats each.
+
+    y: Y's option is judged better; x: X's; same: the same pick; eq: judged equal;
+    unres: no verdict cached; unjudged: one judge failed to judge; mixed: Y's third repeat
+    picks an option with no verdict; bothfailed, yfailed, xfailed: failed rows.
+    The owner's option is o3 and never judged, so only the direct comparison is exercised.
+    """
+    picks, verdicts, opts = {}, {}, dict(cell_options or {})
+    for i, kind in enumerate(kinds, start=1):
+        for rep in (1, 2, 3):
+            picks[(Y, i, rep)] = "o1" if kind == "same" else "o2"
+            if kind in ("bothfailed", "yfailed"):
+                opts[(Y, i, rep)] = {"failed": True}
+            if kind in ("bothfailed", "xfailed"):
+                opts[(X, i, rep)] = {"failed": True}
+        if kind == "mixed":
+            picks[(Y, i, 3)] = "o3"
+        if kind in ("y", "mixed"):
+            verdicts[(i, "o1-vs-o2")] = syn.agree("o2")
+        elif kind == "x":
+            verdicts[(i, "o1-vs-o2")] = syn.agree("o1")
+        elif kind == "eq":
+            verdicts[(i, "o1-vs-o2")] = syn.agree("equal")
+        elif kind == "unjudged":
+            verdicts[(i, "o1-vs-o2")] = {
+                "J1": ("unjudged", "unjudged"),
+                "J2": ("o2", "o2"),
+            }
+    return syn.make_study(
+        root,
+        n_cases=len(kinds),
+        picks=picks,
+        verdicts=verdicts,
+        cell_options=opts,
+        **kw,
+    )
+
+
+# ---------------------------------------------------------------- per-call outcome
+
+
+PUBLIC = {
+    "case_id": "c01",
+    "decision": {
+        "options": [{"id": f"o{i}", "text": f"Option text {i}."} for i in (1, 2, 3)]
+    },
+}
+
+
+def cell(pick="o1", failed=False):
+    return {
+        "failed": failed,
+        "pick": None
+        if failed
+        else {"pick_option_id": pick, "pick_text": f"text {pick}"},
+    }
+
+
+@pytest.mark.parametrize(
+    ("pick", "verdict", "expected"),
+    [
+        ("o3", None, "agree"),
+        ("o1", "o1", "better"),
+        ("o1", "o3", "worse"),
+        ("o1", "equal", "equal"),
+        ("o1", "unjudged", "unknown"),
+        ("o1", "insufficient_evidence", "unknown"),
+        ("o1", "o2", "unknown"),  # names an option that is not in the pair
+        ("o1", None, "unknown"),  # nothing cached
+    ],
+)
+def test_per_call_outcome_against_the_owner(pick, verdict, expected):
+    cache = (
+        {}
+        if verdict is None
+        else {("c01", judge.pair_key(pick, "o3")): {"verdict": verdict}}
+    )
+    got = score.call_outcome(PUBLIC, "o3", cell(pick), cache)
+    assert got["outcome"] == expected
+    assert (
+        got["outcome"] != "equal" or verdict == "equal"
+    )  # nothing but a real equal verdict is equal
+
+
+def test_a_failed_row_is_failed_not_an_agreement_or_an_unknown():
+    assert (
+        score.call_outcome(PUBLIC, "o3", cell(failed=True), {})["outcome"] == "failed"
+    )
+
+
+def test_a_pick_outside_the_options_is_judged_under_its_novel_key():
+    novel = {
+        "failed": False,
+        "pick": {"pick_option_id": "o9", "pick_text": "Something new."},
+    }
+    side, _ = judge.resolve_sides(
+        PUBLIC, novel["pick"], {"pick_option_id": "o3", "pick_text": ""}
+    )
+    cache = {("c01", side["id"]): {"verdict": side["id"]}}
+    assert side["id"].startswith("novel-")
+    assert score.call_outcome(PUBLIC, "o3", novel, cache)["outcome"] == "better"
+    empty = {"failed": False, "pick": {"pick_option_id": "o9", "pick_text": ""}}
+    assert score.call_outcome(PUBLIC, "o3", empty, cache)["outcome"] == "unknown"
+
+
+# ---------------------------------------------------------------- per-arm scores
+
+
+@pytest.fixture
+def arm_study(tmp_path):
+    """One arm, six cases, owner picks o3. Outcomes by case (three repeats each):
+    c01 agree; c02 better; c03 worse; c04 equal; c05 unknown (one judge unjudged, one equal);
+    c06 agree then two failed rows."""
+    picks = {("v0-t1b", 1, r): "o3" for r in (1, 2, 3)}
+    picks.update({("v0-t1b", 2, r): "o1" for r in (1, 2, 3)})
+    picks.update({("v0-t1b", 3, r): "o2" for r in (1, 2, 3)})
+    picks.update({("v0-t1b", 4, r): "o1" for r in (1, 2, 3)})
+    picks.update({("v0-t1b", 5, r): "o1" for r in (1, 2, 3)})
+    picks[("v0-t1b", 6, 1)] = "o3"
+    return syn.make_study(
+        tmp_path / "study",
+        n_cases=6,
+        arms=("v0-t1b",),
+        picks=picks,
+        cell_options={
+            ("v0-t1b", 6, 2): {"failed": True},
+            ("v0-t1b", 6, 3): {"failed": True},
+        },
+        verdicts={
+            (2, "o1-vs-o3"): syn.agree("o1"),
+            (3, "o2-vs-o3"): syn.agree("o3"),
+            (4, "o1-vs-o3"): syn.agree("equal"),
+            (5, "o1-vs-o3"): {"J1": ("unjudged", "unjudged"), "J2": ("equal", "equal")},
+        },
+    )
+
+
+def test_q_counts_failed_rows_against_the_arm_and_leaves_unknowns_out(arm_study):
+    arm = arm_of(run_score(arm_study), "v0-t1b")
+    # per-case values: c01 1, c02 1, c03 0, c04 1, c05 none (all unknown), c06 1 of 3 known
+    values = [1.0, 1.0, 0.0, 1.0, 1 / 3]
+    assert arm["valid_cases"] == 6
+    assert arm["q"]["value"] == pytest.approx(sum(values) / 5, abs=1e-6)
+    assert arm["failed"] == 2
+    # bounds: every unknown as a failure, then as a success, over all six cases
+    assert arm["q"]["unknown_lo"] == pytest.approx((3 + 1 / 3) / 6, abs=1e-6)
+    assert arm["q"]["unknown_hi"] == pytest.approx((4 + 1 / 3) / 6, abs=1e-6)
+    assert arm["q"]["unknown_lo"] < arm["q"]["value"] < arm["q"]["unknown_hi"]
+
+
+def test_q_bootstrap_interval_is_the_seeded_case_resampling_interval(arm_study):
+    arm = arm_of(run_score(arm_study), "v0-t1b")
+    want = stats.bootstrap(
+        [1.0, 1.0, 0.0, 1.0, 1 / 3], lambda v: sum(v) / len(v), 917, 200
+    )
+    assert (arm["q"]["boot_lo"], arm["q"]["boot_hi"]) == (r6(want[0]), r6(want[1]))
+
+
+def test_unjudged_and_insufficient_never_count_as_equal(arm_study):
+    scores = run_score(arm_study)
+    arm = arm_of(scores, "v0-t1b")
+    assert (
+        arm["bwe"]["u"] == 3 and arm["bwe"]["e"] == 3
+    )  # c05 unknown, c04 equal; never mixed
+    private = json.loads((arm_study / "scores" / "scores-private.json").read_text())
+    c05 = [r for r in private["rows"] if r["case_id"] == "c05"]
+    assert {r["outcome"] for r in c05} == {"unknown"} and {
+        r["verdict"] for r in c05
+    } == {"unjudged"}
+
+
+def test_better_worse_equal_unknown_counts_and_per_repeat_rates(arm_study):
+    bwe = arm_of(run_score(arm_study), "v0-t1b")["bwe"]
+    assert (bwe["b"], bwe["w"], bwe["e"], bwe["u"], bwe["differing"]) == (
+        3,
+        3,
+        3,
+        3,
+        12,
+    )
+    for part in bwe[
+        "per_repeat"
+    ]:  # 4 differing calls per repeat: below 10, so no rates
+        assert (part["b"], part["w"], part["e"], part["u"], part["differing"]) == (
+            1,
+            1,
+            1,
+            1,
+            4,
+        )
+        assert part["rates"] is None
+
+
+def test_per_repeat_rates_appear_only_with_ten_differing_calls_and_empty_is_null(
+    tmp_path,
+):
+    picks = {
+        ("v0-t1b", n, 1): "o1" for n in range(1, 13)
+    }  # repeat 1: 12 differing, unknown
+    picks.update(
+        {("v0-t1b", n, r): "o3" for n in range(1, 13) for r in (2, 3)}
+    )  # agree
+    root = syn.make_study(tmp_path / "s", n_cases=12, arms=("v0-t1b",), picks=picks)
+    per = arm_of(run_score(root), "v0-t1b")["bwe"]["per_repeat"]
+    assert per[0]["differing"] == 12 and per[0]["rates"]["u"]["value"] == 1.0
+    lo, hi = stats.wilson(12, 12)
+    assert (per[0]["rates"]["u"]["lo"], per[0]["rates"]["u"]["hi"]) == (r6(lo), r6(hi))
+    assert per[1]["differing"] == 0 and per[1]["rates"] is None  # null, not zero
+
+
+def test_agreement_per_repeat_with_wilson_intervals(arm_study):
+    agreement = arm_of(run_score(arm_study), "v0-t1b")["agreement"]
+    expected = [
+        (2, 6),
+        (1, 6),
+        (1, 6),
+    ]  # c01 and c06 agree in repeat 1; c01 alone after
+    for part, (k, n) in zip(agreement["per_repeat"], expected, strict=True):
+        lo, hi = stats.wilson(k, n)
+        assert (part["k"], part["n"], part["lo"], part["hi"]) == (k, n, r6(lo), r6(hi))
+    assert agreement["mean"] == pytest.approx((2 / 6 + 1 / 6 + 1 / 6) / 3, abs=1e-6)
+
+
+def test_cost_per_case_sums_every_unit_of_a_panel_call(tmp_path):
+    opts = {
+        ("v0-t1b", 1, r): {"units": ("seat-1", "seat-2", "chair")} for r in (1, 2, 3)
+    }
+    root = syn.make_study(
+        tmp_path / "s", n_cases=1, arms=("v0-t1b",), picks={}, cell_options=opts
+    )
+    arm = arm_of(run_score(root), "v0-t1b")
+    assert (
+        arm["tokens_per_case"] == 360.0 and arm["seconds_per_case"] == 6.0
+    )  # 3 units x (120, 2.0)
+
+
+@pytest.mark.parametrize(
+    "over", [{"proof": "transcript"}, {"status": "substituted"}, {"status": "unknown"}]
+)
+def test_a_call_without_gateway_proof_is_not_valid_and_not_scored(tmp_path, over):
+    opts = {("v0-t1b", 1, r): over for r in (1, 2, 3)}
+    root = syn.make_study(
+        tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={}, cell_options=opts
+    )
+    arm = arm_of(run_score(root), "v0-t1b")
+    assert (arm["valid_cases"], arm["invalid"]["cases"]) == (1, 1)
+    private = json.loads((root / "scores" / "scores-private.json").read_text())
+    reasons = {r["invalid_reason"] for r in private["rows"] if r["case_id"] == "c01"}
+    assert len(reasons) == 1 and "gateway proof" in reasons.pop()
+
+
+# ---------------------------------------------------------------- stability (N1, N2, GAP-3, M2)
+
+
+def test_all_agree_share_uses_valid_cases_and_valid_repeats_only(tmp_path):
+    arm = "v0-t1b"
+    invalid = {"state": "complete-invalid"}
+    picks = {
+        (arm, 2, 2): "o2",  # c02 disagrees with itself
+        (
+            arm,
+            5,
+            3,
+        ): "o2",  # c05: the third repeat is INVALID, so its different pick is ignored
+    }
+    opts = {
+        (arm, 3, 2): {**invalid, "outcome": "timeout"},
+        (arm, 3, 3): invalid,  # c03: one valid repeat only, so the case is left out
+        (arm, 4, 3): invalid,  # c04: two valid repeats that agree
+        (arm, 5, 3): invalid,
+        (arm, 6, 2): {"failed": True},  # c06: a failed row never agrees
+    }
+    root = syn.make_study(
+        tmp_path / "s", n_cases=6, arms=(arm,), picks=picks, cell_options=opts
+    )
+    scores = run_score(root)
+    got = arm_of(scores, arm)
+    assert got["valid_cases"] == 5 and got["invalid"]["cases"] == 1  # c03 only
+    assert got["stability"]["all_agree_share"] == pytest.approx(
+        3 / 5, abs=1e-6
+    )  # c01, c04, c05
+    assert got["stability"]["all_agree_cases"] == 3
+    assert scores["n"] == 6
+    assert got["invalid"]["calls"] == 4 and got["invalid"]["timeouts"] == 1
+    assert got["invalid"]["substitution_rate"] == pytest.approx(4 / 18, abs=1e-6)
+
+
+def test_all_agree_share_is_present_and_correct_per_arm(tmp_path):
+    picks = {("v0-t1b", n, r): "o1" for n in (1, 2) for r in (1, 2, 3)}
+    picks[("v0-t1b", 2, 3)] = "o2"  # baseline: c01 agrees, c02 does not
+    picks.update({(Y, n, r): "o1" for n in (1, 2) for r in (1, 2, 3)})  # Y: both agree
+    root = syn.make_study(tmp_path / "s", n_cases=2, picks=picks)
+    scores = run_score(root)
+    assert arm_of(scores, "v0-t1b")["stability"]["all_agree_share"] == 0.5
+    assert arm_of(scores, Y)["stability"]["all_agree_share"] == 1.0
+    assert "repeat_range" in arm_of(scores, Y)["stability"]
+
+
+def test_an_arm_with_no_valid_case_has_null_scores(tmp_path):
+    opts = {("v0-t1b", 1, r): {"state": "complete-invalid"} for r in (1, 2, 3)}
+    root = syn.make_study(
+        tmp_path / "s", n_cases=1, arms=("v0-t1b",), picks={}, cell_options=opts
+    )
+    arm = arm_of(run_score(root), "v0-t1b")
+    assert (
+        arm["valid_cases"] == 0
+        and arm["q"]["value"] is None
+        and arm["q"]["boot_lo"] is None
+    )
+    assert arm["stability"]["all_agree_share"] is None
+
+
+# ---------------------------------------------------------------- the decision ladder
+
+
+LADDER = [
+    (["y"] * 8 + ["x"] + ["same"], "BETTER", 8, 1),
+    (["y"] * 7 + ["x"] + ["same"] * 2, "NOT SHOWN WORSE", 7, 1),
+    (["y"] + ["x"] * 7 + ["same"] * 2, "LEANS WORSE", 1, 7),
+    (["x"] * 8 + ["same"] * 2, "WORSE", 0, 8),
+    (["y"] * 3 + ["x"] + ["same"] * 6, "UNINFORMATIVE", 3, 1),  # k+ + k- below 6
+]
+
+
+@pytest.mark.parametrize(("kinds", "outcome", "k_plus", "k_minus"), LADDER)
+def test_the_ladder_outcomes_and_their_comparable_status(
+    tmp_path, kinds, outcome, k_plus, k_minus
+):
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
+    assert (comp["k_plus"], comp["k_minus"]) == (k_plus, k_minus)
+    assert comp["outcome"] == outcome
+    assert (
+        comp["comparable"] == 10 and comp["non_comparable"] == []
+    )  # COMPARABLE: nothing left out
+    assert comp["p_sign"] == pytest.approx(stats.sign_test(k_plus, k_minus), abs=1e-6)
+    assert (
+        comp["same_pick_ties"] == 3 * kinds.count("same")
+        and comp["judged_equal_ties"] == 0
+    )
+    total = k_plus + k_minus
+    cp = stats.clopper_pearson(k_plus, total)
+    assert (comp["cp_lo"], comp["cp_hi"]) == (r6(cp[0]), r6(cp[1]))
+    want_split = stats.min_split(total)
+    assert comp["min_split"] == (None if want_split is None else list(want_split))
+    assert comp["role"] == "primary" and comp["no_verdict_reasons"] == []
+
+
+def test_the_outcome_lines_carry_the_interval_the_minimum_split_and_the_equivalence_note(
+    tmp_path,
+):
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", ["y"] * 8 + ["x"] + ["same"])))
+    lines = comp["lines"]
+    assert lines[0].startswith("95 percent Clopper-Pearson interval for k+/(k+ + k-): ")
+    assert lines[1].startswith(
+        "Smallest split that would reach p < 0.05 at k+ + k- = 9: "
+    )
+    assert (
+        lines[2] == "BETTER. Not an equivalence result; offloading is the owner's call."
+    )
+    assert lines[3] == "This outcome covers models served as requested"
+    assert comp["outcome_text"] == lines[2]
+
+
+def test_a_sparse_comparison_prints_the_null_interval_and_no_split(tmp_path):
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", ["same"] * 10)))
+    assert (comp["k_plus"], comp["k_minus"], comp["cp_lo"], comp["min_split"]) == (
+        0,
+        0,
+        None,
+        None,
+    )
+    assert comp["p_sign"] == 1.0 and comp["outcome"] == "UNINFORMATIVE"
+    assert "not defined" in comp["lines"][0] and ": none" in comp["lines"][1]
+
+
+def test_uninformative_when_the_combined_equal_share_exceeds_a_half(tmp_path):
+    kinds = (
+        ["y"] * 3 + ["x"] * 3 + ["eq"] * 8
+    )  # k+ + k- = 6, so only the equal share can flatten it
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
+    assert (comp["k_plus"], comp["k_minus"]) == (3, 3) and comp[
+        "judged_equal_ties"
+    ] == 24
+    assert comp["equal_share"] == pytest.approx(8 / 14, abs=1e-6)
+    assert comp["outcome"] == "UNINFORMATIVE"
+
+
+def test_an_equal_share_of_a_half_or_less_does_not_flatten_the_outcome(tmp_path):
+    kinds = ["y"] * 3 + ["x"] * 3 + ["eq"] * 5 + ["same"] * 3
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
+    assert comp["equal_share"] == pytest.approx(5 / 11, abs=1e-6)
+    assert comp["outcome"] == "NOT SHOWN WORSE"
+
+
+def test_no_verdict_when_comparable_cases_fall_below_ceil_nine_tenths_of_n_with_worst_case(
+    tmp_path,
+):
+    kinds = ["y"] * 6 + [
+        "x",
+        "same",
+        "y",
+        "y",
+    ]  # cases 9 and 10 keep one valid repeat of Y
+    opts = {(Y, n, r): {"state": "complete-invalid"} for n in (9, 10) for r in (2, 3)}
+    scores = run_score(kinds_study(tmp_path / "s", kinds, cell_options=opts))
+    comp = comp_of(scores)
+    assert (
+        comp["k_plus"],
+        comp["k_minus"],
+        comp["comparable"],
+        comp["comparable_needed"],
+    ) == (6, 1, 8, 9)
+    assert comp["outcome"] == "NO VERDICT"
+    assert [c["case_id"] for c in comp["non_comparable"]] == ["c09", "c10"]
+    assert "1 resolved pair(s) among 1 repeat(s)" in comp["non_comparable"][0]["reason"]
+    assert comp["no_verdict_reasons"] == ["8 comparable cases, fewer than 9"]
+    # worst case: both left-out cases counted once as k-, once as k+
+    assert comp["worst_case"]["as_k_minus"] == {
+        "k_plus": 6,
+        "k_minus": 3,
+        "p_sign": r6(stats.sign_test(6, 3)),
+        "outcome": "NOT SHOWN WORSE",
+    }
+    assert comp["worst_case"]["as_k_plus"] == {
+        "k_plus": 8,
+        "k_minus": 1,
+        "p_sign": r6(stats.sign_test(8, 1)),
+        "outcome": "BETTER",
+    }
+    assert arm_of(scores, Y)["invalid"]["cases"] == 2  # reported beside comparability
+
+
+def test_exactly_ceil_nine_tenths_of_n_comparable_cases_still_gives_a_verdict(tmp_path):
+    kinds = ["y"] * 9 + ["same"]
+    opts = {(Y, 9, r): {"state": "complete-invalid"} for r in (2, 3)}
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds, cell_options=opts)))
+    assert comp["comparable"] == 9 and comp["outcome"] == "BETTER"
+
+
+def test_no_verdict_when_more_than_ten_percent_of_required_pairs_are_unresolved(
+    tmp_path,
+):
+    kinds = ["y"] * 7 + [
+        "mixed"
+    ] * 3  # 7 + 3 x 2 = 13 distinct pairs, 3 of them unjudged
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
+    assert (comp["required_pairs"], comp["unresolved_pairs"], comp["comparable"]) == (
+        13,
+        3,
+        10,
+    )
+    assert comp["unresolved_share"] == pytest.approx(3 / 13, abs=1e-6)
+    assert comp["outcome"] == "NO VERDICT"
+    assert comp["no_verdict_reasons"] == ["3 of 13 required pairs unresolved"]
+
+
+def test_exactly_ten_percent_unresolved_still_gives_a_verdict(tmp_path):
+    kinds = ["y"] * 8 + ["mixed", "same"]  # 8 + 2 = 10 distinct pairs, 1 unresolved
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
+    assert (comp["required_pairs"], comp["unresolved_pairs"]) == (10, 1)
+    assert comp["outcome"] == "BETTER" and (comp["k_plus"], comp["k_minus"]) == (9, 0)
+
+
+def test_an_unjudged_pair_is_unresolved_never_a_judged_tie(tmp_path):
+    comp = comp_of(
+        run_score(kinds_study(tmp_path / "s", ["y"] * 8 + ["unjudged", "same"]))
+    )
+    assert comp["unresolved_pairs"] == 1 and comp["judged_equal_ties"] == 0
+    assert [c["case_id"] for c in comp["non_comparable"]] == [
+        "c09"
+    ]  # no resolved pair in that case
+
+
+@pytest.mark.parametrize("gate", ["calibration_passed", "isolation_ok"])
+def test_no_verdict_when_calibration_or_isolation_failed(tmp_path, gate):
+    scores = run_score(
+        kinds_study(tmp_path / "s", ["y"] * 8 + ["x"] + ["same"]), **{gate: False}
+    )
+    comp = comp_of(scores)
+    assert comp["outcome"] == "NO VERDICT" and len(comp["no_verdict_reasons"]) == 1
+    assert scores["gates"][gate] is False
+
+
+def test_both_rows_failed_scores_zero_and_is_resolved(tmp_path):
+    kinds = ["y"] * 8 + ["x", "bothfailed"]
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
+    assert (comp["k_plus"], comp["k_minus"]) == (8, 1)
+    assert (
+        comp["both_failed_ties"] == 3
+        and comp["comparable"] == 10
+        and comp["unresolved_pairs"] == 0
+    )
+    assert comp["same_pick_ties"] == 0 and comp["judged_equal_ties"] == 0
+
+
+def test_a_failed_row_loses_to_a_decision_in_the_direct_comparison(tmp_path):
+    kinds = (
+        ["xfailed"] * 7 + ["yfailed"] + ["same"] * 2
+    )  # X failed: Y wins; Y failed: X wins
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
+    assert (comp["k_plus"], comp["k_minus"]) == (7, 1)
+    assert comp["mean_direct"]["value"] == pytest.approx((7 - 1) / 10, abs=1e-6)
+
+
+def test_direct_pair_kinds_and_scores():
+    cache = {("c01", "o1-vs-o2"): {"verdict": "o2"}}
+    ok = lambda o: {"failed": False, "pick": {"pick_option_id": o, "pick_text": ""}}  # noqa: E731
+    bad = {"failed": True, "pick": None}
+    assert score._direct_pair(PUBLIC, ok("o2"), ok("o1"), cache)["score"] == 1
+    assert score._direct_pair(PUBLIC, ok("o1"), ok("o2"), cache)["score"] == -1
+    assert score._direct_pair(PUBLIC, ok("o1"), ok("o1"), cache)["kind"] == "same-pick"
+    assert score._direct_pair(PUBLIC, ok("o1"), ok("o3"), cache) == {
+        "kind": "unresolved",
+        "score": None,
+        "key": "o1-vs-o3",
+        "verdict": None,
+    }
+    assert score._direct_pair(PUBLIC, bad, bad, cache)["score"] == 0
+    assert score._direct_pair(PUBLIC, bad, ok("o1"), cache)["score"] == -1
+    assert score._direct_pair(PUBLIC, ok("o1"), bad, cache)["score"] == 1
+
+
+def test_mean_direct_has_its_own_bootstrap_interval(tmp_path):
+    kinds = ["y"] * 8 + ["x"] + ["same"]
+    comp = comp_of(run_score(kinds_study(tmp_path / "s", kinds)))
+    scores = [1.0] * 8 + [-1.0, 0.0]
+    want = stats.bootstrap(scores, lambda v: sum(v) / len(v), 917, 200)
+    assert comp["mean_direct"] == {
+        "value": 0.7,
+        "boot_lo": r6(want[0]),
+        "boot_hi": r6(want[1]),
+    }
+
+
+# ---------------------------------------------------------------- pre-registered roles (FR-A-079)
+
+
+def test_pre_registered_comparison_roles_and_the_reference_arm(tmp_path):
+    arms = ("v0-t1b", "v0-t3", "panel-wonsol", "panel-small3", "panel-small2")
+    root = syn.make_study(tmp_path / "s", n_cases=10, arms=arms, picks={})
+    scores = run_score(
+        root,
+        extra_comparisons=[
+            ("panel-wonsol", "v0-t1b"),
+            ("panel-small3", "panel-small2"),
+        ],
+    )
+    got = [(c["y"], c["x"], c["role"], c["reading"]) for c in scores["comparisons"]]
+    assert got == [
+        ("panel-small3", "v0-t1b", "primary", None),
+        ("panel-small2", "v0-t1b", "secondary", None),
+        ("panel-small3", "v0-t3", "secondary", None),
+        ("panel-small2", "v0-t3", "secondary", None),
+        ("v0-t3", "v0-t1b", "secondary", "panel-vs-model"),
+        ("panel-wonsol", "v0-t1b", "exploratory", None),
+        ("panel-small3", "panel-small2", "exploratory", None),
+    ]
+    assert comp_of(scores, "panel-wonsol", "v0-t1b")["outcome"] == "REFERENCE ONLY"
+    assert (
+        comp_of(scores, "panel-small3", "panel-small2")["outcome"] != "REFERENCE ONLY"
+    )
+
+
+def test_a_comparison_is_skipped_when_an_arm_is_absent(tmp_path):
+    root = syn.make_study(tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={})
+    assert run_score(root)["comparisons"] == []
+
+
+# ---------------------------------------------------------------- the scores files
+
+
+def test_scores_json_has_the_fr_a_078_fields_and_no_text(arm_study):
+    scores = run_score(arm_study)
+    assert (
+        scores["schema"] == "decide-eval-scores/2"
+        and scores["freeze_root"] == syn.FREEZE_ROOT
+    )
+    assert (scores["study_id"], scores["scored_at"], scores["n"], scores["E"]) == (
+        "synthetic-s1",
+        NOW,
+        6,
+        6,
+    )
+    arm = arm_of(scores, "v0-t1b")
+    assert {
+        "arm_id",
+        "valid_cases",
+        "q",
+        "agreement",
+        "bwe",
+        "failed",
+        "invalid",
+        "stability",
+        "tokens_per_case",
+        "seconds_per_case",
+    } <= set(arm)
+    assert {"value", "boot_lo", "boot_hi", "unknown_lo", "unknown_hi"} <= set(arm["q"])
+    assert {"cases", "calls", "substitution_rate", "timeouts"} == set(arm["invalid"])
+    assert {"all_agree_share", "repeat_range"} <= set(arm["stability"])
+    assert {"J1", "J2", "split_rate", "combined_equal_share"} <= set(scores["judges"])
+    text = (arm_study / "scores" / "scores.json").read_text()
+    for planted in (
+        "Synthetic rationale",
+        "Synthetic reason",
+        "Synthetic invented owner words",
+        "Synthetic fact",
+    ):
+        assert planted not in text
+    assert json.loads(text) == scores
+
+
+def test_judges_block_reports_flips_equal_shares_and_splits(tmp_path):
+    verdicts = {
+        (1, "o1-vs-o3"): {
+            "J1": ("o1", "o3"),
+            "J2": ("o1", "o1"),
+        },  # J1 flips direction: equal, order sensitive
+        (2, "o1-vs-o3"): {
+            "J1": ("o1", "o1"),
+            "J2": ("o3", "o3"),
+        },  # judges split: equal
+        (3, "o1-vs-o3"): syn.agree("o1"),
+        (4, "o1-vs-o3"): syn.agree("insufficient_evidence"),
+    }
+    picks = {("v0-t1b", n, r): "o1" for n in range(1, 5) for r in (1, 2, 3)}
+    root = syn.make_study(
+        tmp_path / "s", n_cases=4, arms=("v0-t1b",), picks=picks, verdicts=verdicts
+    )
+    judges = run_score(root)["judges"]
+    assert judges["J1"] == {
+        "flip_rate": pytest.approx(1 / 3, abs=1e-6),
+        "equal_share": 0.25,
+    }
+    assert judges["J2"] == {"flip_rate": 0.0, "equal_share": 0.0}
+    assert judges["split_rate"] == 0.5  # cases 1 and 2
+    assert judges["combined_equal_share"] == 0.5  # the same two cases
+
+
+def test_the_private_scores_file_holds_what_the_report_needs(tmp_path):
+    arm = "v0-t1b"
+    picks = {(arm, 1, r): "o1" for r in (1, 2, 3)}  # c01: recommended o1, owner o1
+    picks.update(
+        {(arm, 2, r): "o2" for r in (1, 2, 3)}
+    )  # c02: recommended o2, owner o3, later reversed
+    picks.update({(arm, 3, r): "o3" for r in (1, 2, 3)})  # c03: no recommendation
+    root = syn.make_study(
+        tmp_path / "s",
+        n_cases=3,
+        arms=(arm,),
+        picks=picks,
+        human={1: "o1", 2: "o3", 3: "o3"},
+        recommended={1: "o1", 2: "o2"},
+        reversed_cases=(2,),
+        verdicts={(2, "o2-vs-o3"): syn.agree("o3")},
+    )
+    run_score(root)
+    private = json.loads((root / "scores" / "scores-private.json").read_text())
+    assert (
+        private["schema"] == "decide-eval-scores-private/1"
+        and private["freeze_root"] == syn.FREEZE_ROOT
+    )
+    assert private["cases"]["c02"] == {
+        "human_option_id": "o3",
+        "agent_recommended_option_id": "o2",
+        "had_recommendation": True,
+        "later_reversed": True,
+    }
+    row = next(r for r in private["rows"] if (r["case_id"], r["repeat"]) == ("c01", 1))
+    assert (
+        row["rationale"] == "Synthetic rationale v0-t1b c01 r1."
+        and row["outcome"] == "agree"
+    )
+    later = private["later_reversed"][arm]
+    assert (later["cases"], later["calls"], later["worse"], later["q"]) == (
+        ["c02"],
+        3,
+        3,
+        0.0,
+    )
+    rec = private["recommendation"]
+    assert (rec["cases_with_recommendation"], rec["owner_followed"]) == (2, 1)
+    assert (
+        rec["arms"][arm]["k"] == 6 and rec["arms"][arm]["n"] == 6
+    )  # the arm matched both recommendations
+    (pair,) = private["verdicts"]
+    assert (
+        pair["pair_key"] == "o2-vs-o3"
+        and pair["detail"]["J1"][0]["reason"] == "Synthetic reason J1 1."
+    )
+
+
+def test_a_pilot_study_writes_the_pilot_files(tmp_path):
+    root = syn.make_study(
+        tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={}, pilot=True
+    )
+    scores = run_score(root)
+    assert scores["pilot"] is True
+    names = sorted(p.name for p in (root / "scores").iterdir())
+    assert names == ["pilot-scores-private.json", "pilot-scores.json"]
+
+
+def test_public_dir_receives_scores_json_while_the_private_file_stays_in_the_study(
+    tmp_path,
+):
+    root = syn.make_study(tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={})
+    committed = tmp_path / "committed"
+    run_score(root, public_dir=committed)
+    assert (committed / "scores" / "scores.json").is_file()
+    assert (root / "scores" / "scores-private.json").is_file()
+    assert not (root / "scores" / "scores.json").exists()
+
+
+def test_same_inputs_give_byte_identical_scores_apart_from_scored_at(tmp_path):
+    texts = []
+    for name, now in (("a", "2026-02-02T00:00:00Z"), ("b", "2027-03-04T05:06:07Z")):
+        root = kinds_study(tmp_path / name, ["y"] * 7 + ["x"] + ["mixed"] + ["same"])
+        run_score(root, now=now)
+        public = (root / "scores" / "scores.json").read_bytes().decode()
+        private = (root / "scores" / "scores-private.json").read_bytes().decode()
+        texts.append(
+            (public.replace(now, "T"), private.replace(now, "T"), now in public)
+        )
+    assert texts[0] == texts[1] and texts[0][2]
+
+
+def test_the_analysis_plan_file_is_read_when_no_plan_is_passed(tmp_path):
+    root = syn.make_study(
+        tmp_path / "s", n_cases=2, arms=("v0-t1b",), picks={}, plan_file=True
+    )
+    assert run_score(root, plan=None)["n"] == 2
+
+
+def test_load_plan_reads_key_value_lines_and_keeps_defaults(tmp_path):
+    path = tmp_path / "analysis-plan.md"
+    path.write_text(
+        "# Plan\n- `bootstrap_seed`: 4242\n* comparable_fraction = 0.8\nunresolved_max: 0.05\n"
+        "wide_margin_bad_ratio: 0.75\n",
+        encoding="utf-8",
+    )
+    plan = score.load_plan(path)
+    assert (
+        plan["bootstrap_seed"],
+        plan["comparable_fraction"],
+        plan["unresolved_max"],
+    ) == (4242, 0.8, 0.05)
+    assert plan["bootstrap_n"] == 10000 and plan["equal_share_max"] == 0.5
+    assert (
+        "wide_margin_bad_ratio" not in plan
+    )  # frozen with the scorers, read by the later Opus study
+
+
+def test_a_plan_without_a_seed_is_refused(tmp_path, capsys):
+    root = syn.make_study(tmp_path / "s", n_cases=1, arms=("v0-t1b",), picks={})
+    with pytest.raises(SystemExit) as err:
+        run_score(root, plan={"bootstrap_n": 10})
+    assert err.value.code == 1 and "E-NO-PLAN" in capsys.readouterr().err
+
+
+# ---------------------------------------------------------------- outcome texts and imports
+
+
+def generated_texts(tmp_path) -> list[str]:
+    texts = [score.NOT_EQUIVALENCE_LINE, score.COVERAGE_LINE, *score.OUTCOMES]
+    texts += [score.outcome_text(o) for o in score.OUTCOMES]
+    for i, (kinds, *_rest) in enumerate(LADDER):
+        scores = run_score(kinds_study(tmp_path / f"l{i}", kinds))
+        texts += [line for c in scores["comparisons"] for line in c["lines"]]
+        texts += [c["outcome"] for c in scores["comparisons"]]
+    texts += [json.dumps(scores)]
+    return texts
+
+
+def test_the_word_equivalent_never_appears_in_any_generated_outcome_text(tmp_path):
+    for text in generated_texts(tmp_path):
+        assert "equivalent" not in text.lower(), text
+    assert score.outcome_text("BETTER").endswith(
+        "Not an equivalence result; offloading is the owner's call."
+    )
+    for outcome in score.OUTCOMES:
+        assert score.outcome_text(outcome).count("equivalence") == 1
+    with pytest.raises(ValueError):
+        score.outcome_text("EQUIVALENT")
+
+
+def test_the_score_module_source_never_spells_the_word_equivalent():
+    source = Path(score.__file__).read_text(encoding="utf-8")
+    assert "equivalent" not in source.lower()
+
+
+def test_every_outcome_the_ladder_can_produce_is_a_known_outcome():
+    for k_plus in range(0, 12):
+        for k_minus in range(0, 12):
+            assert score.ladder(k_plus, k_minus) in (
+                "BETTER",
+                "WORSE",
+                "NOT SHOWN WORSE",
+                "LEANS WORSE",
+            )
+    assert set(score.OUTCOMES) >= {
+        "BETTER",
+        "WORSE",
+        "NOT SHOWN WORSE",
+        "LEANS WORSE",
+        "NO VERDICT",
+        "UNINFORMATIVE",
+    }
+
+
+EVAL_DIR = Path(score.__file__).resolve().parent
+PKG = "superclaude.cli.review.decide.eval"
+SIBLINGS = {
+    f"{PKG}.{name}" for name in ("calls", "cases", "judge", "leak", "stats", "score")
+}
+LIVE = {f"{PKG}.{name}" for name in ("runner", "evidence", "proxy", "case_audit")}
+
+
+@pytest.mark.parametrize("module", ["calls", "score"])
+def test_the_modules_import_only_the_standard_library_and_each_other(module):
+    tree = ast.parse((EVAL_DIR / f"{module}.py").read_text(encoding="utf-8"))
+    names: set[str] = set()
+    for node in ast.walk(tree):
+        if isinstance(node, ast.Import):
+            names.update(a.name for a in node.names)
+        elif isinstance(node, ast.ImportFrom):
+            assert node.level == 0, "no relative imports"
+            base = node.module or ""
+            names.update(
+                [base] if base != PKG else [f"{PKG}.{a.name}" for a in node.names]
+            )
+    outside = {
+        n
+        for n in names
+        if n.split(".")[0] not in sys.stdlib_module_names and n not in SIBLINGS
+    }
+    assert not outside, outside
+    assert not names & (LIVE | {"subprocess", "superclaude.cli.pipeline.process"})
+    assert "os.system" not in (EVAL_DIR / f"{module}.py").read_text(encoding="utf-8")
diff --git a/tests/review/decide/eval/test_score_guards.py b/tests/review/decide/eval/test_score_guards.py
new file mode 100644
index 000000000..22dd31182
--- /dev/null
+++ b/tests/review/decide/eval/test_score_guards.py
@@ -0,0 +1,291 @@
+"""Tests for the score-time guards (Task 9, RV-10): score once, no open calls, matching
+freeze_root, a run-state file. Fake run-state and verdict files, synthetic studies only."""
+
+from __future__ import annotations
+
+import json
+import sys
+from pathlib import Path
+
+import pytest
+
+sys.path.insert(0, str(Path(__file__).resolve().parent / "fixtures"))
+
+import synthetic_study as syn  # noqa: E402
+
+from superclaude.cli.review.decide.eval import calls, cases, leak, score  # noqa: E402
+
+NOW = "2026-02-02T00:00:00Z"
+ARM = "v0-t1b"
+
+
+def run_score(root: Path, manifest: str = syn.FREEZE_ROOT, **over):
+    kw = {
+        "calibration_passed": True,
+        "isolation_ok": True,
+        "plan": syn.PLAN,
+        "now": NOW,
+    }
+    kw.update(over)
+    return score.score_study(root, manifest, **kw)
+
+
+def study(tmp_path: Path, **kw) -> Path:
+    kw.setdefault("verdicts", {(1, "o1-vs-o3"): syn.agree("o1")})
+    return syn.make_study(tmp_path / "study", n_cases=2, arms=(ARM,), picks={}, **kw)
+
+
+def open_entry(call_id="p1", state="pending", attempt=1, unit="seat-9"):
+    return {
+        "call_id": call_id,
+        "arm_id": ARM,
+        "case_id": "c01",
+        "repeat": 1,
+        "unit": unit,
+        "attempt": attempt,
+        "state": state,
+        "updated_at": syn.T0,
+    }
+
+
+@pytest.fixture
+def no_key_reads(monkeypatch):
+    """Fail if anything opens a key file: the guards must refuse before that."""
+
+    def boom(*_a, **_k):
+        raise AssertionError("a key file was opened before the guards passed")
+
+    monkeypatch.setattr(leak, "load_study_keys", boom)
+    monkeypatch.setattr(cases, "load_key", boom)
+
+
+def refused(root: Path, capsys, code: str, **kw) -> None:
+    with pytest.raises(SystemExit) as err:
+        run_score(root, **kw)
+    assert err.value.code == 1  # eval subcommands exit 0, 1 or 2 only
+    assert code in capsys.readouterr().err
+    assert not (root / "scores").exists()  # nothing was written
+
+
+# ---------------------------------------------------------------- scored once
+
+
+def test_a_second_score_exits_one_already_scored_and_changes_nothing(tmp_path, capsys):
+    root = study(tmp_path)
+    run_score(root)
+    before = {p.name: p.read_bytes() for p in (root / "scores").iterdir()}
+    with pytest.raises(SystemExit) as err:
+        run_score(root, now="2030-01-01T00:00:00Z")
+    assert err.value.code == 1 and "E-ALREADY-SCORED" in capsys.readouterr().err
+    assert {p.name: p.read_bytes() for p in (root / "scores").iterdir()} == before
+
+
+@pytest.mark.parametrize(
+    "leftover",
+    [
+        "scores.json",
+        "scores-private.json",
+        "pilot-scores.json",
+        "pilot-scores-private.json",
+    ],
+)
+def test_any_earlier_scores_file_blocks_scoring(tmp_path, capsys, leftover):
+    root = study(tmp_path)
+    (root / "scores").mkdir()
+    (root / "scores" / leftover).write_text("{}", encoding="utf-8")
+    with pytest.raises(SystemExit) as err:
+        run_score(root)
+    assert err.value.code == 1 and "E-ALREADY-SCORED" in capsys.readouterr().err
+
+
+def test_a_scores_file_in_the_public_dir_blocks_scoring_too(tmp_path, capsys):
+    root = study(tmp_path)
+    committed = tmp_path / "committed"
+    (committed / "scores").mkdir(parents=True)
+    (committed / "scores" / "scores.json").write_text("{}", encoding="utf-8")
+    with pytest.raises(SystemExit):
+        run_score(root, public_dir=committed)
+    assert "E-ALREADY-SCORED" in capsys.readouterr().err
+
+
+def test_assert_not_scored_passes_on_a_fresh_study(tmp_path):
+    score.assert_not_scored(study(tmp_path))  # returns normally
+
+
+# ---------------------------------------------------------------- pending and running calls
+
+
+@pytest.mark.parametrize("state", ["pending", "running"])
+def test_a_pending_or_running_call_blocks_scoring_before_any_key_is_opened(
+    tmp_path, capsys, no_key_reads, state
+):
+    root = study(tmp_path, extra_state=[open_entry(state=state)])
+    refused(root, capsys, "E-CALLS-OPEN")
+
+
+def test_an_interrupted_call_blocks_scoring(tmp_path, capsys, no_key_reads):
+    root = study(
+        tmp_path, extra_state=[open_entry(state="interrupted", unit="v0", attempt=2)]
+    )
+    refused(root, capsys, "E-CALLS-OPEN")
+
+
+def test_a_retry_that_completed_clears_an_interrupted_attempt(tmp_path):
+    root = study(
+        tmp_path,
+        cell_options={(ARM, 1, 1): {"state": "interrupted"}},
+        extra_state=[
+            open_entry(call_id="retry", state="complete-valid", attempt=2, unit="v0")
+        ],
+    )
+    assert (
+        run_score(root)["n"] == 2
+    )  # scored; the retry has no evidence row, so that repeat is not valid
+
+
+def test_a_call_that_finished_invalid_does_not_block(tmp_path):
+    root = study(tmp_path, cell_options={(ARM, 1, 1): {"state": "complete-invalid"}})
+    assert (
+        run_score(root)["arms"][0]["valid_cases"] == 2
+    )  # two valid repeats remain in case c01
+
+
+def test_a_missing_run_state_file_is_refused(tmp_path, capsys, no_key_reads):
+    root = study(tmp_path)
+    (root / calls.RUN_STATE_FILE).unlink()
+    refused(root, capsys, "E-NO-RUN-STATE")
+
+
+def test_an_invalid_run_state_file_is_refused(tmp_path, capsys, no_key_reads):
+    root = study(tmp_path)
+    (root / calls.RUN_STATE_FILE).write_text(
+        json.dumps({"schema": "wrong/1", "calls": []}), encoding="utf-8"
+    )
+    refused(root, capsys, "E-RUN-STATE")
+
+
+def test_assert_no_open_calls_returns_the_state_when_nothing_is_open(tmp_path):
+    state = score.assert_no_open_calls(study(tmp_path), syn.FREEZE_ROOT)
+    assert state["freeze_root"] == syn.FREEZE_ROOT and len(state["calls"]) == 6
+
+
+# ---------------------------------------------------------------- freeze_root
+
+
+def rewrite(path: Path, **changes) -> None:
+    obj = json.loads(path.read_text(encoding="utf-8"))
+    obj.update(changes)
+    path.write_text(json.dumps(obj), encoding="utf-8")
+
+
+def test_a_manifest_with_another_freeze_root_is_refused(tmp_path, capsys, no_key_reads):
+    refused(study(tmp_path), capsys, "E-FREEZE-ROOT", manifest="some-other-root")
+
+
+def test_a_run_state_file_with_another_freeze_root_is_refused(
+    tmp_path, capsys, no_key_reads
+):
+    root = study(tmp_path)
+    rewrite(root / calls.RUN_STATE_FILE, freeze_root="stale-root")
+    refused(root, capsys, "E-FREEZE-ROOT")
+
+
+def test_a_completion_record_with_another_freeze_root_is_refused(
+    tmp_path, capsys, no_key_reads
+):
+    root = study(tmp_path)
+    rewrite(
+        root / "runs" / ARM / "c02" / "run-3" / "eval" / "complete.json",
+        freeze_root="stale-root",
+    )
+    refused(root, capsys, "E-FREEZE-ROOT")
+
+
+def test_a_verdict_file_with_another_freeze_root_is_refused(
+    tmp_path, capsys, no_key_reads
+):
+    root = study(tmp_path)
+    rewrite(
+        root / "judgments" / "c01" / "o1-vs-o3" / "J2-2" / "verdict.json",
+        freeze_root="stale-root",
+    )
+    refused(root, capsys, "E-FREEZE-ROOT")
+
+
+def test_a_seat_completion_record_is_checked_too(tmp_path, capsys, no_key_reads):
+    root = study(tmp_path)
+    seat = (
+        root / "runs" / ARM / "c01" / "run-1" / "seats" / "1" / "eval" / "complete.json"
+    )
+    syn.write_json(seat, {"freeze_root": "stale-root"})
+    refused(root, capsys, "E-FREEZE-ROOT")
+
+
+@pytest.mark.parametrize("content", ['{"complete": true}', "not json", "[]"])
+def test_a_record_without_a_freeze_root_is_refused(
+    tmp_path, capsys, no_key_reads, content
+):
+    root = study(tmp_path)
+    (root / "runs" / ARM / "c01" / "run-1" / "eval" / "complete.json").write_text(
+        content, encoding="utf-8"
+    )
+    refused(root, capsys, "E-FREEZE-ROOT")
+
+
+def test_check_freeze_roots_passes_when_every_file_matches(tmp_path):
+    score.check_freeze_roots(study(tmp_path), syn.FREEZE_ROOT)  # returns normally
+
+
+# ---------------------------------------------------------------- other refusals, and the happy path
+
+
+def test_a_study_inside_a_git_checkout_is_refused(tmp_path, capsys, no_key_reads):
+    repo = tmp_path / "repo"
+    (repo / ".git").mkdir(parents=True)
+    root = syn.make_study(repo / "study", n_cases=1, arms=(ARM,), picks={})
+    with pytest.raises(SystemExit) as err:
+        run_score(root)
+    assert err.value.code == 1 and "E-PRIVATE-ROOT" in capsys.readouterr().err
+    assert not (root / "scores").exists()
+
+
+def test_a_study_without_study_json_is_refused(tmp_path, capsys):
+    root = study(tmp_path)
+    (root / "study.json").unlink()
+    with pytest.raises(SystemExit) as err:
+        run_score(root)
+    assert err.value.code == 1 and "E-NO-STUDY" in capsys.readouterr().err
+
+
+def test_cases_and_keys_that_do_not_match_are_refused(tmp_path, capsys):
+    root = study(tmp_path)
+    (root / "keys" / "c02.key.json").unlink()
+    with pytest.raises(SystemExit) as err:
+        run_score(root)
+    assert err.value.code == 1 and "E-CASES" in capsys.readouterr().err
+
+
+def test_a_clean_study_passes_every_guard_and_opens_the_keys_once(
+    tmp_path, monkeypatch
+):
+    opened = []
+    real = leak.load_study_keys
+
+    def spy(path):
+        opened.append(Path(path))
+        return real(path)
+
+    monkeypatch.setattr(leak, "load_study_keys", spy)
+    root = study(tmp_path)
+    scores = run_score(root)
+    assert opened == [root] and scores["schema"] == "decide-eval-scores/2"
+    assert (root / "scores" / "scores.json").is_file() and (
+        root / "scores" / "scores-private.json"
+    ).is_file()
+
+
+def test_the_score_module_registers_its_key_openers():
+    registered = set(cases.KEY_OPENERS)
+    assert f"{score.__name__}.load_inputs" in registered
+    assert f"{score.__name__}.score_study" in registered
+    assert not registered & set(cases.MODEL_INPUT_PATH)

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
