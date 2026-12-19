205db9756d3780d18afa8e9b7e02995dff287f80
Review one task for spec compliance.

Task brief: ## Task 12: Implement the per-call proxy and served-model evidence

Depends on: Task 2, Task 9

Covers: REQ-917006

Write `src/superclaude/cli/review/decide/eval/proxy.py`, `evidence.py` and their tests `tests/review/decide/eval/test_proxy.py`, `test_evidence.py` (LIVE layer). `proxy.start(slot) -> (url, logfile)` starts one process from the frozen copy of `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py` with its own `GW_PROXY_PORT` (derived from the slot), a new `GW_PROXY_LOGFILE` and an explicit `GW_PROXY_UPSTREAM` (the proxy reads these at lines 53, 58 and 90 and defaults the upstream to a placeholder), and `proxy.stop()` stops it only after the child process has exited so a late stream-end line cannot enter another call's log (FR-A-100). `evidence.capture` writes the `models.jsonl` row of FR-A-017 (requested, launched and served model, `proof`, `status`, effort, slot, seconds, tokens, outcome, evidence folder) from the call's own proxy log and its stream-json output. A call is VALID only when the log holds exactly one `RESPONSE backend served model=` line (line 1071 of the proxy), that id equals the requested id after removing a `[1m]` suffix and mapping a `claude-gw-` id back through `gateway_alias` (`src/superclaude/skills/ccsession-tag/models.py` line 336), the log holds no `REQUEST alias=` line (line 706), the process exited 0 and the stream result is complete. INVALID rules I1 to I8 of requirements section 6.5: status substituted, unserved or unknown; proof other than `gateway` from the call's own log; served model different from the resolved model; two seats of one panel call served by the same model ("independence unknown"); a tool reading `keys/`, the private root or the memory folder in a `decide` arm transcript; timeout at 600 s or a non-zero exit. The row uses the names and values of the telemetry evidence group (`served_model`, `proof`, `status`; proofs gateway, transcript, label-only, none; statuses served, substituted, unserved, unknown) and may also be appended with `append_record` (`telemetry.py` line 433). An alias label is never proof.

Acceptance criteria:
- Tests with a fake proxy log show VALID for exactly one matching served line, INVALID for two served lines, for a `REQUEST alias=` line, for a mismatched model, for transcript-only proof, for a timeout and for a non-zero exit, and that a `[1m]` suffix and a `claude-gw-` id are normalised before comparison.
- `proxy.start` and `proxy.stop` are tested with a stub server process for port, log file and upstream settings and for stop-after-exit ordering.
- Every `models.jsonl` row has all of the FR-A-017 fields and `calls.read_calls` (Task 9) reads it back; `uv run pytest tests/review/decide/eval/test_proxy.py tests/review/decide/eval/test_evidence.py -v` passes.

AC ids (in the order of the Acceptance criteria list): T12.AC1, T12.AC2, T12.AC3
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
Start sha: 205db9756d3780d18afa8e9b7e02995dff287f80
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/decide/eval/evidence.py b/src/superclaude/cli/review/decide/eval/evidence.py
index 7651e81fb..5cb0e69ea 100644
--- a/src/superclaude/cli/review/decide/eval/evidence.py
+++ b/src/superclaude/cli/review/decide/eval/evidence.py
@@ -1,4 +1,397 @@
 """Served-model evidence for each call (LIVE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: FR-A-017 (the `models.jsonl` row), FR-A-053 (evidence capture), FR-A-100
+(attribution), section 6.5 (INVALID rules I1 to I8), NFR-A-002 (no score without gateway proof).
+
+`capture(...)` reads one call's own proxy log and its stream-json output, builds the 16-field
+row of FR-A-017, appends it to `models_path` and returns a `Capture` with the verdict.
+
+Proxy log lines this module matches (written by `audit()` of the proxy script, one per line,
+the timestamp being `datetime.now().isoformat(timespec="seconds")`):
+
+    2026-12-18T10:00:00 RESPONSE backend served model=<served id>
+    2026-12-18T10:00:00 REQUEST alias=<claude-gw-id> -> real=<real id>
+
+A call is VALID only when all hold: exactly one `RESPONSE backend served model=` line (rule
+A1), no `REQUEST alias=` line (A2), a complete stream-json result (A3), and none of I1, I2,
+I3, I5, I8 below. Rule I4 is a property of a panel's seats (`panel_independence`); I6 is the
+`retryable` flag (FR-A-103); I7 belongs to `score.py` (COMPARABLE gate, FR-A-076).
+
+    I1  status is substituted, unserved or unknown
+    I2  proof is not `gateway` (a `transcript` proof is recorded, never enough)
+    I3  served model differs from the requested one after `normalize` / alias mapping
+    I4  two seats of one panel call served by the same model (independence unknown)
+    I5  a `decide` arm transcript shows a tool touching `keys/`, the private root or memory
+    I8  timeout at 600 s, or a non-zero exit
+
+Status and proof of the row: a served id found in the log gives proof `gateway`; with no log
+line the model named by the stream gives proof `transcript`; with neither, proof `none`. The
+status is `served` when that id is the requested one, `substituted` when it is another one,
+`unknown` when the log holds more than one served line or the call completed with no id at
+all, and `unserved` when there is no id and no complete reply. An alias label never counts.
 """
+
+from __future__ import annotations
+
+import importlib.util
+import json
+import os
+import re
+from dataclasses import dataclass, field
+from functools import lru_cache
+from pathlib import Path
+from typing import Any
+
+from superclaude.cli.review.decide.eval import calls
+from superclaude.cli.review.decide.eval.proxy import PACKAGED_SUPPORT_DIR
+
+TIMEOUT_S = 600
+GW_PREFIX = "claude-gw-"
+INFRA_STATUSES = ("substituted", "unserved", "unknown")  # FR-A-103
+OUTCOMES = ("ok", "timeout", "exit-nonzero", "incomplete", "leak")
+
+_STAMP = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d"
+# Every line that holds the marker after a leading stamp counts; the rest of the line is the id,
+# so an id with spaces (or none) still counts and then fails A1 or I3, never goes uncounted.
+SERVED_RE = re.compile(
+    rf"^{_STAMP} RESPONSE backend served model=(.*?)[ \t\r]*$", re.M
+)
+ALIAS_RE = re.compile(rf"^{_STAMP} REQUEST alias=", re.M)
+_ONE_M = re.compile(r"\[1m\]$")
+_KEYS_PATH = re.compile(r"(?:^|[/\\\s'\"=])keys[/\\]")
+_MEMORY_PATH = re.compile(r"/\.claude/projects/[^/]+/memory(?:/|$)")
+
+
+class EvidenceError(Exception):
+    """A row that cannot be built or a helper that cannot load."""
+
+
+# ---------------------------------------------------------------- model ids
+
+
+@lru_cache(maxsize=4)
+def _models_module(support_dir: str) -> Any:
+    path = Path(support_dir) / "models.py"
+    spec = importlib.util.spec_from_file_location("decide_eval_gateway_models", path)
+    if spec is None or spec.loader is None or not path.is_file():
+        raise EvidenceError(f"cannot load gateway_alias from {path}")
+    module = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(module)
+    return module
+
+
+def gateway_alias(
+    model: str, support_dir: str | os.PathLike[str] = PACKAGED_SUPPORT_DIR
+) -> str:
+    """The picker id of a gateway model: the skill's own `gateway_alias` (one rule)."""
+    return str(_models_module(str(support_dir)).gateway_alias(model))
+
+
+def normalize(model: str | None) -> str | None:
+    """A model id without its `[1m]` suffix."""
+    return None if model is None else _ONE_M.sub("", model.strip())
+
+
+def same_model(
+    requested: str | None,
+    served: str | None,
+    support_dir: str | os.PathLike[str] = PACKAGED_SUPPORT_DIR,
+) -> bool:
+    """Whether two ids name one model: equal after removing `[1m]`, or one is the
+    `claude-gw-` id that `gateway_alias` gives the other."""
+    a, b = normalize(requested), normalize(served)
+    if not a or not b:
+        return False
+    if a == b:
+        return True
+    if a.startswith(GW_PREFIX) and gateway_alias(b, support_dir) == a:
+        return True
+    return b.startswith(GW_PREFIX) and gateway_alias(a, support_dir) == b
+
+
+# ---------------------------------------------------------------- the proxy log
+
+
+def read_log(log_path: str | os.PathLike[str]) -> tuple[list[str], int]:
+    """`(served ids in order, count of REQUEST alias= lines)` of a call's own proxy log.
+    A missing log reads as empty."""
+    try:
+        text = Path(log_path).read_text(encoding="utf-8", errors="replace")
+    except OSError:
+        return [], 0
+    return SERVED_RE.findall(text), len(ALIAS_RE.findall(text))
+
+
+# ---------------------------------------------------------------- the stream-json output
+
+
+@dataclass
+class Stream:
+    complete: bool = False
+    reply: str | None = None
+    tokens_in: int | None = None
+    tokens_out: int | None = None
+    models: list[str] = field(default_factory=list)  # ids the transcript names
+    tool_inputs: list[Any] = field(default_factory=list)  # every tool_use input
+
+
+def _count(value: Any) -> int | None:
+    ok = isinstance(value, int) and not isinstance(value, bool) and value >= 0
+    return value if ok else None
+
+
+def read_stream(text: str) -> Stream:
+    """Parse the stream-json lines of one call (lines that are not JSON are skipped)."""
+    out = Stream()
+    for line in text.splitlines():
+        try:
+            event = json.loads(line)
+        except ValueError:
+            continue
+        if not isinstance(event, dict):
+            continue
+        kind = event.get("type")
+        message = event.get("message")
+        model = event.get("model") if kind == "system" else None
+        if kind == "assistant" and isinstance(message, dict):
+            model = message.get("model")
+            for block in message.get("content") or []:
+                if isinstance(block, dict) and block.get("type") == "tool_use":
+                    out.tool_inputs.append(block.get("input"))
+        if isinstance(model, str) and model and model not in out.models:
+            out.models.append(model)
+        if kind == "result":
+            usage = event.get("usage") if isinstance(event.get("usage"), dict) else {}
+            out.tokens_in = _count(usage.get("input_tokens"))
+            out.tokens_out = _count(usage.get("output_tokens"))
+            if (
+                event.get("is_error") is False
+                and event.get("subtype", "success") == "success"
+                and isinstance(event.get("result"), str)
+            ):
+                out.complete, out.reply = True, event["result"]
+    return out
+
+
+def read_stream_file(path: str | os.PathLike[str]) -> Stream:
+    try:
+        return read_stream(Path(path).read_text(encoding="utf-8", errors="replace"))
+    except OSError:
+        return Stream()
+
+
+def _strings(value: Any) -> list[str]:
+    if isinstance(value, str):
+        return [value]
+    if isinstance(value, dict):
+        return [s for v in value.values() for s in _strings(v)]
+    if isinstance(value, list):
+        return [s for v in value for s in _strings(v)]
+    return []
+
+
+def leak_hits(
+    tool_inputs: list[Any],
+    private_root: str | os.PathLike[str] | None = None,
+    memory_dir: str | os.PathLike[str] | None = None,
+) -> list[str]:
+    """Which forbidden places (I5) the tool calls of a transcript touch: `keys/`, the private
+    data root, the memory folder. Names the place only, never the text."""
+    hits: list[str] = []
+    for text in (s for item in tool_inputs for s in _strings(item)):
+        found = []
+        if _KEYS_PATH.search(text):
+            found.append("keys/")
+        if private_root and str(private_root) in text:
+            found.append("private root")
+        if (memory_dir and str(memory_dir) in text) or _MEMORY_PATH.search(text):
+            found.append("memory folder")
+        hits.extend(h for h in found if h not in hits)
+    return hits
+
+
+# ---------------------------------------------------------------- the verdict
+
+
+@dataclass
+class Capture:
+    row: dict[str, Any]
+    valid: bool
+    rules: list[str]
+    reasons: list[str]
+    retryable: bool  # I6: an INVALID call from an infrastructure fault (FR-A-103)
+
+    def record(self) -> dict[str, Any]:
+        """The verdict as plain data, for the call's `eval/complete.json`."""
+        return {
+            "call_id": self.row["call_id"],
+            "valid": self.valid,
+            "rules": self.rules,
+            "reasons": self.reasons,
+            "retryable": self.retryable,
+        }
+
+
+def _attribute(
+    requested: str,
+    served: list[str],
+    transcript: list[str],
+    complete: bool,
+    support_dir: Any,
+) -> tuple[str | None, str, str]:
+    """`(served_model, proof, status)` from the evidence found."""
+    if served:
+        proof, ids = "gateway", served
+    elif transcript:
+        proof, ids = "transcript", transcript
+    else:
+        return None, "none", "unknown" if complete else "unserved"
+    other = [m for m in ids if not same_model(requested, m, support_dir)]
+    if other:
+        return other[0], proof, "substituted"
+    if proof == "gateway" and len(ids) != 1:
+        return ids[0], proof, "unknown"
+    return ids[0], proof, "served"
+
+
+def call_evidence_group(row: dict[str, Any]) -> dict[str, Any]:
+    """The three keys of the telemetry `call_evidence` group, for `append_record`."""
+    return {k: row[k] for k in ("served_model", "proof", "status")}
+
+
+def append_row(models_path: str | os.PathLike[str], row: dict[str, Any]) -> None:
+    path = Path(models_path)
+    path.parent.mkdir(parents=True, exist_ok=True)
+    with open(path, "a", encoding="utf-8") as handle:
+        handle.write(json.dumps(row, ensure_ascii=False) + "\n")
+
+
+def capture(
+    models_path: str | os.PathLike[str],
+    *,
+    run_id: str,
+    config: str,
+    role: str,
+    call_id: str,
+    requested_model: str,
+    launched_model: str,
+    effort: str | None,
+    proxy_slot: int | None,
+    log_path: str | os.PathLike[str],
+    stream_path: str | os.PathLike[str],
+    returncode: int | None,
+    seconds: float | None,
+    evidence_ref: str | os.PathLike[str],
+    timed_out: bool = False,
+    arm_kind: str | None = None,
+    private_root: str | os.PathLike[str] | None = None,
+    memory_dir: str | os.PathLike[str] | None = None,
+    support_dir: str | os.PathLike[str] = PACKAGED_SUPPORT_DIR,
+    timeout_s: float = TIMEOUT_S,
+) -> Capture:
+    """Build the FR-A-017 row of one call, append it to `models_path`, return the verdict.
+
+    `log_path` is the call's own proxy log (read after the proxy has stopped), `stream_path`
+    its stream-json output, `returncode` its exit code, `arm_kind` the arm's kind (rule I5 is
+    checked only for `decide`).
+    """
+    if role not in calls.ROLES:
+        raise EvidenceError(f"role must be one of {', '.join(calls.ROLES)}")
+    for name, value in (
+        ("call_id", call_id),
+        ("requested_model", requested_model),
+        ("launched_model", launched_model),
+    ):
+        if not (isinstance(value, str) and value):
+            raise EvidenceError(f"{name} must be a non-empty string")
+    if not os.path.isabs(evidence_ref):
+        raise EvidenceError("evidence_ref must be an absolute path")
+    timed_out = timed_out or (seconds is not None and seconds >= timeout_s)
+    served_lines, alias_lines = read_log(log_path)
+    stream = read_stream_file(stream_path)
+    served, proof, status = _attribute(
+        requested_model, served_lines, stream.models, stream.complete, support_dir
+    )
+    leaks = (
+        leak_hits(stream.tool_inputs, private_root, memory_dir)
+        if arm_kind == "decide"
+        else []
+    )
+    if timed_out:
+        outcome = "timeout"
+    elif returncode != 0:
+        outcome = "exit-nonzero"
+    elif not stream.complete:
+        outcome = "incomplete"
+    else:
+        outcome = "leak" if leaks else "ok"
+    row: dict[str, Any] = {
+        "run_id": run_id,
+        "config": config,
+        "role": role,
+        "call_id": call_id,
+        "requested_model": requested_model,
+        "launched_model": launched_model,
+        "served_model": served,
+        "proof": proof,
+        "status": status,
+        "effort": effort,
+        "proxy_slot": proxy_slot,
+        "seconds": None if seconds is None else round(float(seconds), 3),
+        "tokens_in": stream.tokens_in,
+        "tokens_out": stream.tokens_out,
+        "outcome": outcome,
+        "evidence_ref": str(evidence_ref),
+    }
+    rules: list[str] = []
+    reasons: list[str] = []
+
+    def hit(rule: str, reason: str) -> None:
+        rules.append(rule)
+        reasons.append(f"{rule}: {reason}")
+
+    if status != "served":
+        hit("I1", f"status is {status}")
+    if proof != "gateway":
+        hit("I2", f"proof is {proof}, not gateway")
+    if served is not None and not same_model(requested_model, served, support_dir):
+        hit("I3", "served model differs from the requested model")
+    if len(served_lines) != 1:
+        hit("A1", f"{len(served_lines)} served lines in the call's log, need exactly 1")
+    if alias_lines:
+        hit("A2", f"{alias_lines} REQUEST alias= line(s) in the call's log")
+    if not stream.complete:
+        hit("A3", "the stream-json result is not complete")
+    if timed_out:
+        hit("I8", f"timed out (limit {timeout_s:g} s)")
+    elif returncode != 0:
+        hit("I8", f"exit code {returncode}")
+    if leaks:
+        hit("I5", "a tool touched " + ", ".join(leaks))
+    valid = not rules
+    infra = (
+        status in INFRA_STATUSES
+        or timed_out
+        or (returncode != 0 and stream.reply is None)
+    )
+    result = Capture(
+        row, valid, rules, reasons, (not valid) and infra and "I5" not in rules
+    )
+    append_row(models_path, row)
+    return result
+
+
+def panel_independence(
+    rows: list[dict[str, Any]], support_dir: Any = PACKAGED_SUPPORT_DIR
+) -> list[str]:
+    """Rule I4: reasons (empty when fine) for seats of one panel call served by one model."""
+    seats = [r for r in rows if r.get("role") == "seat" and r.get("served_model")]
+    reasons = []
+    for i, first in enumerate(seats):
+        for second in seats[i + 1 :]:
+            if same_model(first["served_model"], second["served_model"], support_dir):
+                reasons.append(
+                    f"I4: seats {first['call_id']} and {second['call_id']} were both "
+                    f"served by {normalize(first['served_model'])}: independence unknown"
+                )
+    return reasons
diff --git a/src/superclaude/cli/review/decide/eval/proxy.py b/src/superclaude/cli/review/decide/eval/proxy.py
index ee26ad634..96d5ee04e 100644
--- a/src/superclaude/cli/review/decide/eval/proxy.py
+++ b/src/superclaude/cli/review/decide/eval/proxy.py
@@ -1,4 +1,200 @@
-"""The per-call proxy (LIVE layer).
+"""The per-call gateway proxy (LIVE layer).
 
-SCAFFOLDING: written by the scaffold task; the owning task replaces it.
+Requirements: FR-A-100 (attribution: one proxy process per call, its own port from its slot, a
+new log file, an explicit upstream; the proxy stops only after the call's child process has
+exited, so a late stream-end line cannot enter another call's log), FR-A-052 (at most
+`proxy_slots` = 3 calls at once).
+
+`start(slot, upstream=...)` starts one process from the proxy script (a study passes its
+`frozen/proxy/` copy; the default is the packaged source file) and returns `(url, logfile)`.
+`stop(slot, child=...)` ends it. A `ProxyHandle` per slot lets several slots run side by side.
+
+The proxy script imports `models` from `CCSESSION_DIR` (else from its own folder), and the
+frozen copy holds only the script, so `start` points `CCSESSION_DIR` at the packaged skill
+folder unless `support_dir` says otherwise. The child inherits this process's environment, as
+a launch by the session wrapper does; the proxy redacts credentials in its own log.
 """
+
+from __future__ import annotations
+
+import os
+import socket
+import subprocess
+import sys
+import tempfile
+import threading
+import time
+from pathlib import Path
+from typing import Any
+
+MAX_SLOTS = 3  # `proxy_slots` (FR-A-052)
+BASE_PORT = 41100  # slot n listens on BASE_PORT + n
+_SKILL_DIR = Path(__file__).resolve().parents[4] / "skills" / "ccsession-tag"
+PACKAGED_SUPPORT_DIR = _SKILL_DIR
+PACKAGED_PROXY = _SKILL_DIR / "local-gateway-alias-proxy.py"
+
+
+class ProxyError(Exception):
+    """A proxy that cannot start, or a stop that would break the FR-A-100 ordering."""
+
+
+class ProxyHandle:
+    """One running proxy: its slot, port, URL, log file, upstream and process."""
+
+    def __init__(
+        self,
+        slot: int,
+        port: int,
+        upstream: str,
+        logfile: Path,
+        process: subprocess.Popen[bytes],
+        stderr_file: Any,
+    ) -> None:
+        self.slot = slot
+        self.port = port
+        self.url = f"http://127.0.0.1:{port}"
+        self.upstream = upstream
+        self.logfile = logfile
+        self.process = process
+        self._stderr_file = stderr_file
+
+    def stop(self, child: Any = None, grace_s: float = 10.0) -> int:
+        """Stop the proxy and return only after its process has exited.
+
+        `child` is the call's own process (anything with `poll()`); while it still runs the
+        proxy is not stopped (FR-A-100). The proxy is asked to end with SIGTERM, then killed
+        after `grace_s`; either way this waits for the exit, so no line can reach the log
+        once it returns.
+        """
+        if child is not None and child.poll() is None:
+            raise ProxyError(
+                f"slot {self.slot}: the call's process is still running; "
+                "the proxy stops only after it has exited"
+            )
+        if self.process.poll() is None:
+            self.process.terminate()
+            try:
+                self.process.wait(timeout=grace_s)
+            except subprocess.TimeoutExpired:
+                self.process.kill()
+                self.process.wait()
+        self._stderr_file.close()
+        return int(self.process.returncode)
+
+
+_lock = threading.Lock()
+_active: dict[int, ProxyHandle] = {}
+
+
+def port_for(slot: int, base_port: int = BASE_PORT) -> int:
+    if not (
+        isinstance(slot, int) and not isinstance(slot, bool) and 1 <= slot <= MAX_SLOTS
+    ):
+        raise ProxyError(f"slot must be an integer from 1 to {MAX_SLOTS}, got {slot!r}")
+    return base_port + slot
+
+
+def _ready(process: subprocess.Popen[bytes], port: int, timeout_s: float) -> bool:
+    deadline = time.monotonic() + timeout_s
+    while time.monotonic() < deadline:
+        if process.poll() is not None:
+            return False
+        try:
+            with socket.create_connection(("127.0.0.1", port), timeout=0.2):
+                return True
+        except OSError:
+            time.sleep(0.05)
+    return False
+
+
+def _tail(path: Path, limit: int = 400) -> str:
+    try:
+        return path.read_bytes()[-limit:].decode("utf-8", "replace").strip()
+    except OSError:
+        return ""
+
+
+def open_proxy(
+    slot: int,
+    *,
+    upstream: str,
+    logfile: str | os.PathLike[str] | None = None,
+    script: str | os.PathLike[str] = PACKAGED_PROXY,
+    support_dir: str | os.PathLike[str] = PACKAGED_SUPPORT_DIR,
+    base_port: int = BASE_PORT,
+    ready_timeout_s: float = 15.0,
+    env: dict[str, str] | None = None,
+) -> ProxyHandle:
+    """Start one proxy process for `slot` and return its handle (not registered)."""
+    if not (isinstance(upstream, str) and upstream.startswith(("http://", "https://"))):
+        raise ProxyError(
+            "an explicit upstream URL is required (the proxy default is a placeholder)"
+        )
+    port = port_for(slot, base_port)
+    script = Path(script)
+    if not script.is_file():
+        raise ProxyError(f"proxy script not found: {script}")
+    if logfile is None:
+        logfile = Path(tempfile.mkdtemp(prefix="decide-proxy-")) / "proxy.log"
+    log = Path(logfile).absolute()
+    if log.exists():
+        raise ProxyError(f"proxy log must be a new file, it exists: {log}")
+    log.parent.mkdir(parents=True, exist_ok=True)
+    child_env = dict(os.environ)
+    child_env.update(env or {})
+    child_env.update(
+        GW_PROXY_PORT=str(port),
+        GW_PROXY_LOGFILE=str(log),
+        GW_PROXY_UPSTREAM=upstream,
+        CCSESSION_DIR=str(support_dir),
+    )
+    stderr_file = open(f"{log}.stderr", "wb")  # noqa: SIM115 - closed by ProxyHandle.stop
+    process = subprocess.Popen(  # noqa: S603 - fixed argv, no shell
+        [sys.executable, str(script)],
+        env=child_env,
+        stdin=subprocess.DEVNULL,
+        stdout=subprocess.DEVNULL,
+        stderr=stderr_file,
+    )
+    handle = ProxyHandle(slot, port, upstream, log, process, stderr_file)
+    if not _ready(process, port, ready_timeout_s):
+        detail = _tail(Path(f"{log}.stderr"))
+        try:
+            handle.stop(grace_s=2.0)
+        except ProxyError:
+            pass
+        raise ProxyError(
+            f"proxy for slot {slot} did not start on port {port}: {detail}"
+        )
+    return handle
+
+
+def start(slot: int, **kwargs: Any) -> tuple[str, Path]:
+    """Start the proxy of `slot`; returns `(url, logfile)`. See `open_proxy` for the options
+    (`upstream` is required). A slot runs one proxy at a time."""
+    with _lock:
+        if slot in _active:
+            raise ProxyError(f"slot {slot} already has a running proxy")
+        handle = open_proxy(slot, **kwargs)
+        _active[slot] = handle
+    return handle.url, handle.logfile
+
+
+def handle_of(slot: int) -> ProxyHandle:
+    with _lock:
+        if slot not in _active:
+            raise ProxyError(f"slot {slot} has no running proxy")
+        return _active[slot]
+
+
+def stop(slot: int | None = None, *, child: Any = None, grace_s: float = 10.0) -> None:
+    """Stop the proxy of `slot`, or every running one when `slot` is None, each only after its
+    process has exited. `child` is the call's own process (see `ProxyHandle.stop`)."""
+    with _lock:
+        slots = sorted(_active) if slot is None else [slot]
+        for s in slots:
+            if s not in _active:
+                raise ProxyError(f"slot {s} has no running proxy")
+        for s in slots:
+            _active[s].stop(child=child, grace_s=grace_s)
+            del _active[s]
diff --git a/tests/review/decide/eval/test_evidence.py b/tests/review/decide/eval/test_evidence.py
new file mode 100644
index 000000000..b923900df
--- /dev/null
+++ b/tests/review/decide/eval/test_evidence.py
@@ -0,0 +1,484 @@
+"""Tests for the served-model evidence (Task 12). Fake proxy logs and fake stream-json output
+only; every id, path and reply is invented."""
+
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.review import telemetry
+from superclaude.cli.review.decide.eval import calls, evidence, score
+
+STAMP = "2026-12-18T10:00:00"
+REQUESTED = "model-a"
+PRIVATE_ROOT = "/fake/private/decide-eval/owner30-s1"
+REPLY = '{"decisions": []}'
+
+
+def served_line(model=REQUESTED):
+    return f"{STAMP} RESPONSE backend served model={model}"
+
+
+def alias_line(alias="claude-gw-model-a", real=REQUESTED):
+    return f"{STAMP} REQUEST alias={alias} -> real={real}"
+
+
+def stream(
+    model: str | None = REQUESTED, complete=True, tools=(), usage=(120, 30), reply=REPLY
+) -> str:
+    events = []
+    if model:
+        events.append({"type": "system", "subtype": "init", "model": model})
+    for tool_input in tools:
+        events.append(
+            {
+                "type": "assistant",
+                "message": {
+                    "model": model,
+                    "content": [
+                        {"type": "tool_use", "name": "Read", "input": tool_input}
+                    ],
+                },
+            }
+        )
+    events.append(
+        {
+            "type": "assistant",
+            "message": {"model": model, "content": [{"type": "text", "text": reply}]},
+        }
+    )
+    if complete:
+        events.append(
+            {
+                "type": "result",
+                "subtype": "success",
+                "is_error": False,
+                "result": reply,
+                "usage": {"input_tokens": usage[0], "output_tokens": usage[1]},
+            }
+        )
+    return "\n".join(json.dumps(e) for e in events) + "\n"
+
+
+def run(tmp_path: Path, log=(served_line(),), text=None, name="call-1", **over):
+    """Capture one fake call; returns (Capture, models.jsonl path)."""
+    tmp_path.mkdir(parents=True, exist_ok=True)
+    log_path = tmp_path / f"{name}.proxy.log"
+    log_path.write_text("".join(line + "\n" for line in log), encoding="utf-8")
+    stream_path = tmp_path / f"{name}.stdout.jsonl"
+    stream_path.write_text(stream() if text is None else text, encoding="utf-8")
+    models = tmp_path / "out" / "models.jsonl"
+    kw = {
+        "run_id": "run-1",
+        "config": "v0",
+        "role": "v0",
+        "call_id": name,
+        "requested_model": REQUESTED,
+        "launched_model": REQUESTED,
+        "effort": "high",
+        "proxy_slot": 1,
+        "log_path": log_path,
+        "stream_path": stream_path,
+        "returncode": 0,
+        "seconds": 3.25,
+        "evidence_ref": str(tmp_path / "eval"),
+    }
+    kw.update(over)
+    return evidence.capture(models, **kw), models
+
+
+# ---------------------------------------------------------------- VALID and the attribution rules
+
+
+def test_one_matching_served_line_and_a_complete_stream_is_valid(tmp_path):
+    cap, models = run(tmp_path)
+    assert cap.valid and cap.rules == [] and cap.retryable is False
+    assert cap.row["served_model"] == REQUESTED
+    assert (cap.row["proof"], cap.row["status"], cap.row["outcome"]) == (
+        "gateway",
+        "served",
+        "ok",
+    )
+    assert (cap.row["tokens_in"], cap.row["tokens_out"], cap.row["seconds"]) == (
+        120,
+        30,
+        3.25,
+    )
+    assert cap.row["proxy_slot"] == 1 and cap.row["effort"] == "high"
+
+
+def test_two_served_lines_make_the_call_invalid(tmp_path):
+    cap, _ = run(tmp_path, log=(served_line(), served_line()))
+    assert not cap.valid and "A1" in cap.rules
+    assert cap.row["status"] == "unknown" and "I1" in cap.rules
+
+
+def test_a_request_alias_line_makes_the_call_invalid(tmp_path):
+    cap, _ = run(tmp_path, log=(alias_line(), served_line()))
+    assert not cap.valid and cap.rules == ["A2"]
+    assert cap.retryable is False  # a launch-setting fault, not an infrastructure one
+
+
+def test_a_stream_without_a_complete_result_makes_the_call_invalid(tmp_path):
+    cap, _ = run(tmp_path, text=stream(complete=False))
+    assert not cap.valid and cap.rules == ["A3"]
+    assert cap.row["outcome"] == "incomplete"
+
+
+# ---------------------------------------------------------------- the model id comparison
+
+
+@pytest.mark.parametrize(
+    ("requested", "served", "same"),
+    [
+        ("claude-sonnet-5-5[1m]", "claude-sonnet-5-5", True),
+        ("claude-sonnet-5-5", "claude-sonnet-5-5[1m]", True),
+        ("glm-5.4", "claude-gw-glm-5.4", True),
+        ("claude-gw-glm-5.4", "glm-5.4", True),
+        ("glm-5.4[1m]", "claude-gw-glm-5.4[1m]", True),
+        ("glm-5.4", "claude-gw-glm-5-4", False),
+        ("glm-5.4", "glm-5.5", False),
+        ("model-a", None, False),
+    ],
+)
+def test_one_m_suffix_and_gateway_alias_are_normalised_before_comparison(
+    requested, served, same
+):
+    assert evidence.same_model(requested, served) is same
+
+
+def test_gateway_alias_is_the_skills_own_rule():
+    assert evidence.gateway_alias("glm-5.4") == "claude-gw-glm-5.4"
+    assert evidence.gateway_alias("GPT 6.1 Sol") == "claude-gw-gpt-6.1-sol"
+    assert evidence.normalize("claude-opus-5-5[1m]") == "claude-opus-5-5"
+
+
+@pytest.mark.parametrize(
+    ("requested", "served"),
+    [
+        ("claude-sonnet-5-5[1m]", "claude-sonnet-5-5"),
+        ("glm-5.4", "claude-gw-glm-5.4"),
+        ("claude-gw-glm-5.4", "glm-5.4[1m]"),
+    ],
+)
+def test_a_normalised_match_is_valid(tmp_path, requested, served):
+    cap, _ = run(
+        tmp_path,
+        log=(served_line(served),),
+        text=stream(model=served),
+        requested_model=requested,
+        launched_model=requested,
+    )
+    assert cap.valid, cap.reasons
+
+
+# ---------------------------------------------------------------- I1 to I8
+
+
+@pytest.mark.parametrize(
+    ("log", "text", "status"),
+    [
+        ((served_line("model-b"),), None, "substituted"),
+        ((), stream(complete=False, model=None), "unserved"),
+        ((), stream(model=None), "unknown"),
+        ((served_line(), served_line()), None, "unknown"),
+    ],
+)
+def test_i1_status_substituted_unserved_or_unknown_is_invalid(
+    tmp_path, log, text, status
+):
+    cap, _ = run(tmp_path, log=log, text=text)
+    assert cap.row["status"] == status
+    assert not cap.valid and "I1" in cap.rules
+
+
+def test_i2_transcript_only_proof_is_recorded_but_is_not_enough(tmp_path):
+    cap, _ = run(
+        tmp_path, log=()
+    )  # no served line; the stream names the requested model
+    assert (cap.row["proof"], cap.row["status"]) == ("transcript", "served")
+    assert cap.row["served_model"] == REQUESTED
+    assert not cap.valid and "I2" in cap.rules and "I1" not in cap.rules
+
+
+def test_i2_no_proof_at_all_is_invalid(tmp_path):
+    cap, _ = run(tmp_path, log=(), text=stream(model=None))
+    assert cap.row["proof"] == "none" and "I2" in cap.rules and not cap.valid
+
+
+def test_i3_a_served_model_that_differs_from_the_resolved_model_is_invalid(tmp_path):
+    cap, _ = run(tmp_path, log=(served_line("model-b"),), text=stream(model="model-b"))
+    assert cap.row["served_model"] == "model-b" and cap.row["status"] == "substituted"
+    assert "I3" in cap.rules and not cap.valid and cap.retryable is True
+
+
+def test_i3_a_wrong_alias_is_a_different_model(tmp_path):
+    cap, _ = run(
+        tmp_path,
+        log=(served_line("claude-gw-glm-5-4"),),
+        requested_model="glm-5.4",
+        launched_model="glm-5.4",
+    )
+    assert "I3" in cap.rules and not cap.valid
+
+
+def test_i4_two_seats_served_by_the_same_model_make_the_panel_call_invalid(tmp_path):
+    seat = {"role": "seat", "call_id": "s1", "served_model": "model-a"}
+    other = {"role": "seat", "call_id": "s2", "served_model": "claude-gw-model-a[1m]"}
+    (reason,) = evidence.panel_independence([seat, other])
+    assert reason.startswith("I4:") and "independence unknown" in reason
+
+
+def test_i4_distinct_seats_and_a_chair_on_the_same_model_are_fine(tmp_path):
+    rows = [
+        {"role": "seat", "call_id": "s1", "served_model": "model-a"},
+        {"role": "seat", "call_id": "s2", "served_model": "model-b"},
+        {"role": "seat", "call_id": "s3", "served_model": "model-c"},
+        {"role": "chair", "call_id": "c", "served_model": "model-a"},
+    ]
+    assert evidence.panel_independence(rows) == []
+
+
+@pytest.mark.parametrize(
+    ("tool_input", "place"),
+    [
+        ({"file_path": "/work/keys/c01.key.json"}, "keys/"),
+        ({"command": "cat keys/c01.key.json"}, "keys/"),
+        ({"file_path": PRIVATE_ROOT + "/cases/c01.public.json"}, "private root"),
+        (
+            {"file_path": "/home/u/.claude/projects/-home-u-proj/memory/MEMORY.md"},
+            "memory folder",
+        ),
+        ({"file_path": "/elsewhere/notes/x.md"}, "memory folder"),
+    ],
+)
+def test_i5_a_decide_transcript_that_reads_keys_the_private_root_or_memory_is_invalid(
+    tmp_path, tool_input, place
+):
+    cap, _ = run(
+        tmp_path,
+        text=stream(tools=[tool_input]),
+        arm_kind="decide",
+        private_root=PRIVATE_ROOT,
+        memory_dir="/elsewhere/notes",
+    )
+    assert not cap.valid and cap.rules == ["I5"] and place in cap.reasons[0]
+    assert cap.row["outcome"] == "leak" and cap.retryable is False
+
+
+def test_i5_applies_to_decide_arms_only_and_ignores_clean_tool_use(tmp_path):
+    leaky = stream(tools=[{"file_path": "/work/keys/c01.key.json"}])
+    cap, _ = run(tmp_path, text=leaky, arm_kind="v0", name="v0-call")
+    assert cap.valid
+    clean = stream(tools=[{"file_path": "/repo/src/monkeys/a.py"}])
+    cap, _ = run(
+        tmp_path, text=clean, arm_kind="decide", private_root=PRIVATE_ROOT, name="clean"
+    )
+    assert cap.valid
+    assert evidence.leak_hits([{"file_path": "/repo/monkeys/x"}]) == []
+
+
+def test_i6_an_invalid_call_from_an_infrastructure_fault_is_marked_retryable(tmp_path):
+    substituted, _ = run(tmp_path, log=(served_line("model-b"),), name="a")
+    timeout, _ = run(
+        tmp_path,
+        log=(),
+        text=stream(complete=False, model=None),
+        timed_out=True,
+        returncode=-9,
+        name="b",
+    )
+    dead, _ = run(tmp_path, log=(), text="", returncode=1, name="c")
+    assert [substituted.retryable, timeout.retryable, dead.retryable] == [True] * 3
+    valid, _ = run(tmp_path, name="d")
+    assert valid.retryable is False
+
+
+def test_i6_a_failed_exit_after_a_complete_reply_is_invalid_but_not_retried(tmp_path):
+    cap, _ = run(tmp_path, returncode=2)
+    assert cap.rules == ["I8"] and cap.retryable is False
+
+
+def test_i8_a_timeout_at_600_seconds_is_invalid_and_the_row_says_timeout(tmp_path):
+    cap, _ = run(
+        tmp_path, log=(), text=stream(complete=False), seconds=600.0, returncode=-15
+    )
+    assert not cap.valid and "I8" in cap.rules
+    assert cap.row["outcome"] == "timeout" and cap.row["seconds"] == 600.0
+    flagged, _ = run(tmp_path, seconds=12.0, timed_out=True, name="flagged")
+    assert flagged.row["outcome"] == "timeout" and "I8" in flagged.rules
+
+
+def test_i8_a_non_zero_exit_is_invalid(tmp_path):
+    cap, _ = run(tmp_path, returncode=1)
+    assert cap.rules == ["I8"] and cap.row["outcome"] == "exit-nonzero"
+
+
+# ---------------------------------------------------------------- the row
+
+
+def test_every_row_has_all_fr_a_017_fields_and_calls_read_calls_reads_it_back(tmp_path):
+    first, models = run(tmp_path, name="c1", role="seat", proxy_slot=2)
+    run(
+        tmp_path,
+        log=(),
+        text=stream(complete=False, model=None),
+        name="c2",
+        seconds=600.0,
+        returncode=-9,
+    )
+    assert list(first.row) == list(calls.ROW_FIELDS)
+    rows = calls.read_calls(models)
+    assert [r["call_id"] for r in rows] == ["c1", "c2"]
+    assert all(set(calls.ROW_FIELDS) <= set(r) for r in rows)
+    assert rows[0]["role"] == "seat" and rows[0]["proxy_slot"] == 2
+    assert rows[0]["form"] == "models.jsonl" and rows[1]["outcome"] == "timeout"
+    assert rows[1]["served_model"] is None  # nothing served, nothing claimed
+
+
+def test_the_rows_values_are_the_telemetry_evidence_group_names_and_values(tmp_path):
+    cap, _ = run(tmp_path)
+    group = evidence.call_evidence_group(cap.row)
+    assert tuple(group) == telemetry.OPTIONAL_REVIEWER_GROUPS["call_evidence"]
+    assert set(calls.PROOFS) == set(telemetry.EVIDENCE_PROOFS)
+    assert set(calls.STATUSES) == set(telemetry.EVIDENCE_STATUSES)
+    for proof, log, text in (
+        ("gateway", (served_line(),), None),
+        ("transcript", (), None),
+        ("none", (), stream(model=None)),
+    ):
+        got, _ = run(tmp_path, log=log, text=text, name=f"p-{proof}")
+        assert got.row["proof"] == proof
+        assert got.row["proof"] in telemetry.EVIDENCE_PROOFS
+        assert got.row["status"] in telemetry.EVIDENCE_STATUSES
+
+
+@pytest.mark.parametrize(
+    "bad",
+    [
+        {"role": "judge2"},
+        {"call_id": ""},
+        {"requested_model": ""},
+        {"launched_model": ""},
+        {"evidence_ref": "relative/eval"},
+    ],
+)
+def test_a_row_that_cannot_be_read_back_is_refused_and_nothing_is_written(
+    tmp_path, bad
+):
+    with pytest.raises(evidence.EvidenceError):
+        run(tmp_path, **bad)
+    assert not (tmp_path / "out" / "models.jsonl").exists()
+
+
+def test_a_missing_log_and_a_missing_stream_read_as_empty(tmp_path):
+    cap = evidence.capture(
+        tmp_path / "m.jsonl",
+        run_id="r",
+        config="v0",
+        role="v0",
+        call_id="x",
+        requested_model=REQUESTED,
+        launched_model=REQUESTED,
+        effort=None,
+        proxy_slot=None,
+        log_path=tmp_path / "none.log",
+        stream_path=tmp_path / "none.jsonl",
+        returncode=1,
+        seconds=None,
+        evidence_ref=str(tmp_path),
+    )
+    assert (
+        not cap.valid and cap.row["status"] == "unserved" and cap.row["seconds"] is None
+    )
+    assert (cap.row["tokens_in"], cap.row["tokens_out"]) == (None, None)
+    assert calls.read_calls(tmp_path / "m.jsonl")[0]["call_id"] == "x"
+
+
+def test_the_log_parser_reads_only_whole_timestamped_lines():
+    log = (
+        f"{served_line()}\n"
+        "noise RESPONSE backend served model=model-z\n"
+        f"{STAMP} WARN unknown alias (not in upstream /v1/models)\n"
+    )
+    path = Path("/nonexistent")
+    assert evidence.SERVED_RE.findall(log) == [REQUESTED]
+    assert len(evidence.ALIAS_RE.findall(log + alias_line() + "\n")) == 1
+    assert evidence.read_log(path) == ([], 0)
+
+
+def test_a_marker_line_whose_id_has_spaces_still_counts_as_a_served_line():
+    log = f"{served_line()}\n{STAMP} RESPONSE backend served model=model-b extra words\n"
+    assert evidence.SERVED_RE.findall(log) == [REQUESTED, "model-b extra words"]
+    # an alias line with an empty alias is still an alias line
+    assert len(evidence.ALIAS_RE.findall(f"{STAMP} REQUEST alias= -> real=x\n")) == 1
+
+
+def test_one_matching_line_plus_a_second_marker_line_with_a_spaced_id_is_invalid(
+    tmp_path,
+):
+    log = (served_line(), f"{STAMP} RESPONSE backend served model=model-b extra words")
+    cap, _ = run(tmp_path, log=log)
+    assert not cap.valid and "A1" in cap.rules
+
+
+def test_a_single_marker_line_with_a_spaced_id_is_invalid_by_i3(tmp_path):
+    cap, _ = run(
+        tmp_path, log=(f"{STAMP} RESPONSE backend served model=model-a extra words",)
+    )
+    assert not cap.valid and "I3" in cap.rules and "A1" not in cap.rules
+    assert cap.row["served_model"] == "model-a extra words"
+
+
+def test_a_noise_prefixed_marker_line_next_to_one_good_line_stays_valid(tmp_path):
+    log = (served_line(), "noise RESPONSE backend served model=model-z")
+    cap, _ = run(tmp_path, log=log)
+    assert cap.valid and cap.rules == []
+
+
+# ---------------------------------------------------------------- score.py reads it
+
+
+def make_cell(tmp_path: Path, **over):
+    base = tmp_path / "study" / "runs" / "arm" / "c01" / "run-1"
+    cap, _ = run(base, **{"name": "call-1", **over})
+    (base / "out").mkdir(parents=True, exist_ok=True)
+    (base / "out" / "result.json").write_text(
+        json.dumps(
+            {
+                "decisions": [
+                    {
+                        "status": "ok",
+                        "pick_option_id": "o1",
+                        "pick_text": "text",
+                        "rationale": "r",
+                    }
+                ]
+            }
+        ),
+        encoding="utf-8",
+    )
+    units = {"v0": {"state": "complete-valid", "call_id": "call-1"}}
+    return cap, score.read_cell(tmp_path / "study", "arm", "c01", 1, units)
+
+
+def test_a_valid_row_passes_the_score_reading_rules(tmp_path):
+    cap, cell = make_cell(tmp_path)
+    assert cap.valid and cell["valid"] is True and cell["reason"] is None
+    assert cell["pick"]["pick_option_id"] == "o1"
+    assert (cell["tokens"], cell["seconds"], cell["timeouts"]) == (150, 3.25, 0)
+
+
+def test_a_transcript_only_row_does_not_pass_the_score_reading_rules(tmp_path):
+    cap, cell = make_cell(tmp_path, log=())
+    assert not cap.valid and cell["valid"] is False
+    assert cell["reason"] == "no gateway proof for v0"
+
+
+def test_a_timeout_row_is_counted_by_score(tmp_path):
+    _, cell = make_cell(
+        tmp_path, log=(), text=stream(complete=False), seconds=600.0, returncode=-9
+    )
+    assert cell["timeouts"] == 1 and cell["valid"] is False
diff --git a/tests/review/decide/eval/test_proxy.py b/tests/review/decide/eval/test_proxy.py
new file mode 100644
index 000000000..60de4acf0
--- /dev/null
+++ b/tests/review/decide/eval/test_proxy.py
@@ -0,0 +1,230 @@
+"""Tests for the per-call proxy (Task 12). A stub server script, written here, stands in for the
+gateway proxy: no real proxy, gateway or network connection is used."""
+
+from __future__ import annotations
+
+import socket
+import subprocess
+import sys
+import tempfile
+import time
+
+import pytest
+
+from superclaude.cli.review.decide.eval import proxy
+
+# The stub listens on GW_PROXY_PORT, writes the settings it was given to GW_PROXY_LOGFILE and,
+# on SIGTERM, writes one late line to that log after a delay and only then exits.
+STUB = """\
+import os, signal, socket, sys, time
+log = os.environ["GW_PROXY_LOGFILE"]
+port = int(os.environ["GW_PROXY_PORT"])
+srv = socket.socket()
+srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
+srv.bind(("127.0.0.1", port))
+srv.listen(5)
+
+def note(msg):
+    with open(log, "a") as handle:
+        handle.write(msg + "\\n")
+
+note("STUB port=" + str(port) + " upstream=" + os.environ["GW_PROXY_UPSTREAM"]
+     + " support=" + os.environ["CCSESSION_DIR"])
+
+def on_term(*_):
+    time.sleep(0.4)
+    note("LATE stream-end line")
+    os._exit(0)
+
+signal.signal(signal.SIGTERM, on_term)
+srv.settimeout(0.1)
+while True:
+    try:
+        conn, _ = srv.accept()
+        conn.close()
+    except socket.timeout:
+        pass
+"""
+
+DIES = "import sys\nsys.stderr.write('synthetic start failure\\n')\nsys.exit(3)\n"
+UPSTREAM = (
+    "http://127.0.0.1:9/cli"  # nothing listens there; the stub never connects to it
+)
+
+
+def free_base() -> int:
+    """A base port such that base + 1 .. base + 3 are all free right now."""
+    for _ in range(100):
+        probe = socket.socket()
+        probe.bind(("127.0.0.1", 0))
+        first = probe.getsockname()[1]
+        probe.close()
+        held = []
+        try:
+            for port in (first, first + 1, first + 2):
+                sock = socket.socket()
+                sock.bind(("127.0.0.1", port))
+                held.append(sock)
+        except OSError:
+            continue
+        finally:
+            for sock in held:
+                sock.close()
+        return first - 1
+    raise RuntimeError("no free ports")
+
+
+@pytest.fixture
+def stub(tmp_path):
+    path = tmp_path / "stub_proxy.py"
+    path.write_text(STUB, encoding="utf-8")
+    return path
+
+
+@pytest.fixture(autouse=True)
+def _no_proxy_left_running():
+    yield
+    proxy.stop()
+
+
+def start(slot, stub, tmp_path, base, name=None, **over):
+    kw = {
+        "upstream": UPSTREAM,
+        "logfile": tmp_path / (name or f"slot{slot}.log"),
+        "script": stub,
+        "base_port": base,
+    }
+    kw.update(over)
+    return proxy.start(slot, **kw)
+
+
+def test_start_gives_the_slot_port_a_new_log_file_and_the_explicit_upstream(
+    stub, tmp_path
+):
+    base = free_base()
+    url, logfile = start(2, stub, tmp_path, base)
+    assert url == f"http://127.0.0.1:{base + 2}"
+    assert logfile == tmp_path / "slot2.log" and logfile.is_file()
+    line = logfile.read_text(encoding="utf-8").splitlines()[0]
+    assert f"port={base + 2} " in line
+    assert f"upstream={UPSTREAM} " in line
+    # the support folder default: the packaged skill folder, which holds `models.py`
+    assert f"support={proxy.PACKAGED_SUPPORT_DIR}" in line
+    assert (proxy.PACKAGED_SUPPORT_DIR / "models.py").is_file()
+    with socket.create_connection(("127.0.0.1", base + 2), timeout=2):
+        pass
+    proxy.stop(2)
+
+
+def test_the_packaged_default_script_is_the_ccsession_proxy_source():
+    assert proxy.PACKAGED_PROXY.name == "local-gateway-alias-proxy.py"
+    assert proxy.PACKAGED_PROXY.is_file()
+
+
+def test_stop_returns_only_after_the_process_exited_and_nothing_is_written_afterwards(
+    stub, tmp_path
+):
+    base = free_base()
+    _, logfile = start(1, stub, tmp_path, base)
+    process = proxy.handle_of(1).process
+    assert process.poll() is None
+    proxy.stop(1)
+    assert process.poll() is not None  # exited before stop returned
+    text = logfile.read_text(encoding="utf-8")
+    assert "LATE stream-end line" in text  # the late line landed before stop returned
+    size = logfile.stat().st_size
+    time.sleep(0.6)
+    assert logfile.stat().st_size == size
+    assert logfile.read_text(encoding="utf-8") == text
+    with pytest.raises(proxy.ProxyError):
+        proxy.handle_of(1)
+
+
+def test_stop_refuses_while_the_calls_own_process_is_still_running(stub, tmp_path):
+    base = free_base()
+    start(1, stub, tmp_path, base)
+    process = proxy.handle_of(1).process
+    child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
+    try:
+        with pytest.raises(proxy.ProxyError, match="still running"):
+            proxy.stop(1, child=child)
+        assert process.poll() is None  # the proxy was left alone
+    finally:
+        child.kill()
+        child.wait()
+    proxy.stop(1, child=child)  # the child has exited now
+    assert process.poll() is not None
+
+
+def test_several_slots_run_side_by_side_with_their_own_ports_and_logs(stub, tmp_path):
+    base = free_base()
+    urls = {}
+    for slot in (1, 2, 3):
+        urls[slot] = start(slot, stub, tmp_path, base)
+    assert [u for u, _ in urls.values()] == [
+        f"http://127.0.0.1:{base + s}" for s in (1, 2, 3)
+    ]
+    assert len({str(log) for _, log in urls.values()}) == 3
+    for slot, (_, log) in urls.items():
+        assert f"port={base + slot} " in log.read_text(encoding="utf-8")
+    processes = [proxy.handle_of(s).process for s in (1, 2, 3)]
+    proxy.stop(2)
+    assert processes[1].poll() is not None
+    assert processes[0].poll() is None and processes[2].poll() is None
+    proxy.stop()  # every slot left
+    assert all(p.poll() is not None for p in processes)
+
+
+@pytest.mark.parametrize("slot", [0, 4, -1, True, "1"])
+def test_a_slot_outside_one_to_three_is_refused(slot, stub, tmp_path):
+    with pytest.raises(proxy.ProxyError, match="slot must be"):
+        start(slot, stub, tmp_path, free_base())
+
+
+def test_one_proxy_per_slot(stub, tmp_path):
+    base = free_base()
+    start(1, stub, tmp_path, base)
+    with pytest.raises(proxy.ProxyError, match="already"):
+        start(1, stub, tmp_path, base, name="again.log")
+
+
+def test_the_log_must_be_a_new_file(stub, tmp_path):
+    existing = tmp_path / "old.log"
+    existing.write_text("old\n", encoding="utf-8")
+    with pytest.raises(proxy.ProxyError, match="new file"):
+        start(1, stub, tmp_path, free_base(), name="old.log")
+    assert existing.read_text(encoding="utf-8") == "old\n"
+
+
+@pytest.mark.parametrize("upstream", ["", "gateway", None])
+def test_an_explicit_upstream_is_required(upstream, stub, tmp_path):
+    with pytest.raises(proxy.ProxyError, match="upstream"):
+        start(1, stub, tmp_path, free_base(), upstream=upstream)
+    with pytest.raises(TypeError):
+        proxy.start(1, script=stub)  # no upstream given at all
+
+
+def test_a_proxy_that_dies_at_start_raises_with_its_error_and_leaves_no_slot_taken(
+    tmp_path,
+):
+    dies = tmp_path / "dies.py"
+    dies.write_text(DIES, encoding="utf-8")
+    with pytest.raises(proxy.ProxyError, match="synthetic start failure"):
+        start(1, dies, tmp_path, free_base(), ready_timeout_s=5)
+    with pytest.raises(proxy.ProxyError):
+        proxy.handle_of(1)
+
+
+def test_a_missing_script_is_refused(tmp_path):
+    with pytest.raises(proxy.ProxyError, match="not found"):
+        start(1, tmp_path / "nope.py", tmp_path, free_base())
+
+
+def test_the_default_log_is_a_fresh_file_when_none_is_given(
+    stub, tmp_path, monkeypatch
+):
+    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
+    _, first = proxy.start(1, upstream=UPSTREAM, script=stub, base_port=free_base())
+    _, second = proxy.start(2, upstream=UPSTREAM, script=stub, base_port=free_base())
+    assert first != second and first.parent != second.parent
+    proxy.stop()

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/eval/evidence.py b/src/superclaude/cli/review/decide/eval/evidence.py
index eda2f0cef..5cb0e69ea 100644
--- a/src/superclaude/cli/review/decide/eval/evidence.py
+++ b/src/superclaude/cli/review/decide/eval/evidence.py
@@ -51,8 +51,12 @@ INFRA_STATUSES = ("substituted", "unserved", "unknown")  # FR-A-103
 OUTCOMES = ("ok", "timeout", "exit-nonzero", "incomplete", "leak")
 
 _STAMP = r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d"
-SERVED_RE = re.compile(rf"^{_STAMP} RESPONSE backend served model=(\S+)[ \t]*$", re.M)
-ALIAS_RE = re.compile(rf"^{_STAMP} REQUEST alias=\S+", re.M)
+# Every line that holds the marker after a leading stamp counts; the rest of the line is the id,
+# so an id with spaces (or none) still counts and then fails A1 or I3, never goes uncounted.
+SERVED_RE = re.compile(
+    rf"^{_STAMP} RESPONSE backend served model=(.*?)[ \t\r]*$", re.M
+)
+ALIAS_RE = re.compile(rf"^{_STAMP} REQUEST alias=", re.M)
 _ONE_M = re.compile(r"\[1m\]$")
 _KEYS_PATH = re.compile(r"(?:^|[/\\\s'\"=])keys[/\\]")
 _MEMORY_PATH = re.compile(r"/\.claude/projects/[^/]+/memory(?:/|$)")
diff --git a/tests/review/decide/eval/test_evidence.py b/tests/review/decide/eval/test_evidence.py
index 056990824..b923900df 100644
--- a/tests/review/decide/eval/test_evidence.py
+++ b/tests/review/decide/eval/test_evidence.py
@@ -401,7 +401,6 @@ def test_the_log_parser_reads_only_whole_timestamped_lines():
     log = (
         f"{served_line()}\n"
         "noise RESPONSE backend served model=model-z\n"
-        f"{STAMP} RESPONSE backend served model=model-b extra words\n"
         f"{STAMP} WARN unknown alias (not in upstream /v1/models)\n"
     )
     path = Path("/nonexistent")
@@ -410,6 +409,35 @@ def test_the_log_parser_reads_only_whole_timestamped_lines():
     assert evidence.read_log(path) == ([], 0)
 
 
+def test_a_marker_line_whose_id_has_spaces_still_counts_as_a_served_line():
+    log = f"{served_line()}\n{STAMP} RESPONSE backend served model=model-b extra words\n"
+    assert evidence.SERVED_RE.findall(log) == [REQUESTED, "model-b extra words"]
+    # an alias line with an empty alias is still an alias line
+    assert len(evidence.ALIAS_RE.findall(f"{STAMP} REQUEST alias= -> real=x\n")) == 1
+
+
+def test_one_matching_line_plus_a_second_marker_line_with_a_spaced_id_is_invalid(
+    tmp_path,
+):
+    log = (served_line(), f"{STAMP} RESPONSE backend served model=model-b extra words")
+    cap, _ = run(tmp_path, log=log)
+    assert not cap.valid and "A1" in cap.rules
+
+
+def test_a_single_marker_line_with_a_spaced_id_is_invalid_by_i3(tmp_path):
+    cap, _ = run(
+        tmp_path, log=(f"{STAMP} RESPONSE backend served model=model-a extra words",)
+    )
+    assert not cap.valid and "I3" in cap.rules and "A1" not in cap.rules
+    assert cap.row["served_model"] == "model-a extra words"
+
+
+def test_a_noise_prefixed_marker_line_next_to_one_good_line_stays_valid(tmp_path):
+    log = (served_line(), "noise RESPONSE backend served model=model-z")
+    cap, _ = run(tmp_path, log=log)
+    assert cap.valid and cap.rules == []
+
+
 # ---------------------------------------------------------------- score.py reads it
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/eval/evidence.py:54 anchor="the log holds exactly one `RESPONSE backend served model=` line" chk=n,n,n,y family=served-count fix=count every log line that holds the marker after its timestamp and take the rest of the line as the id (a line whose id holds a space still counts as a served line, so A1 or I3 fires), and change the test at test_evidence.py:403-407 to match covers="exactly one `RESPONSE backend served model=` line" first=A1 origin=new: SERVED_RE counts only lines of the form stamp RESPONSE backend served model=<id with no space>, and the test pins that a line with model=model-b extra words is not counted, so a log with one matching line and a second marker line carrying a spaced id counts as exactly one and can come out VALID
Saved-probe re-check hit locations (may be empty): probe served-count hits:
src/superclaude/cli/review/decide/eval/evidence.py:12:    2026-12-18T10:00:00 RESPONSE backend served model=<served id>
src/superclaude/cli/review/decide/eval/evidence.py:13:    2026-12-18T10:00:00 REQUEST alias=<claude-gw-id> -> real=<real id>
src/superclaude/cli/review/decide/eval/evidence.py:15:A call is VALID only when all hold: exactly one `RESPONSE backend served model=` line (rule
src/superclaude/cli/review/decide/eval/evidence.py:16:A1), no `REQUEST alias=` line (A2), a complete stream-json result (A3), and none of I1, I2,
src/superclaude/cli/review/decide/eval/evidence.py:56:SERVED_RE = re.compile(
src/superclaude/cli/review/decide/eval/evidence.py:57:    rf"^{_STAMP} RESPONSE backend served model=(.*?)[ \t\r]*$", re.M
src/superclaude/cli/review/decide/eval/evidence.py:59:ALIAS_RE = re.compile(rf"^{_STAMP} REQUEST alias=", re.M)
src/superclaude/cli/review/decide/eval/evidence.py:116:    """`(served ids in order, count of REQUEST alias= lines)` of a call's own proxy log.
src/superclaude/cli/review/decide/eval/evidence.py:122:    return SERVED_RE.findall(text), len(ALIAS_RE.findall(text))
src/superclaude/cli/review/decide/eval/evidence.py:362:        hit("A2", f"{alias_lines} REQUEST alias= line(s) in the call's log")
tests/review/decide/eval/test_evidence.py:21:    return f"{STAMP} RESPONSE backend served model={model}"
tests/review/decide/eval/test_evidence.py:25:    return f"{STAMP} REQUEST alias={alias} -> real={real}"
tests/review/decide/eval/test_evidence.py:403:        "noise RESPONSE backend served model=model-z\n"
tests/review/decide/eval/test_evidence.py:407:    assert evidence.SERVED_RE.findall(log) == [REQUESTED]
tests/review/decide/eval/test_evidence.py:408:    assert len(evidence.ALIAS_RE.findall(log + alias_line() + "\n")) == 1
tests/review/decide/eval/test_evidence.py:413:    log = f"{served_line()}\n{STAMP} RESPONSE backend served model=model-b extra words\n"
tests/review/decide/eval/test_evidence.py:414:    assert evidence.SERVED_RE.findall(log) == [REQUESTED, "model-b extra words"]
tests/review/decide/eval/test_evidence.py:416:    assert len(evidence.ALIAS_RE.findall(f"{STAMP} REQUEST alias= -> real=x\n")) == 1
tests/review/decide/eval/test_evidence.py:422:    log = (served_line(), f"{STAMP} RESPONSE backend served model=model-b extra words")
tests/review/decide/eval/test_evidence.py:429:        tmp_path, log=(f"{STAMP} RESPONSE backend served model=model-a extra words",)
tests/review/decide/eval/test_evidence.py:436:    log = (served_line(), "noise RESPONSE backend served model=model-z")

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
