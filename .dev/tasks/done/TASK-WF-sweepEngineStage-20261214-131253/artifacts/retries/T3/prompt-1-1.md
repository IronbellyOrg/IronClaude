b8d02a2edc61583d3176e108f7b421109794b5d5
Review one task for spec compliance.

Task brief: ## Task 3: Let a module read an earlier module's output in the same tick

Edit src/superclaude/cli/engine/contract.py (`ModuleSpec.needs`, `ModuleContext.upstream`), src/superclaude/cli/engine/worker.py (`plan_tick`, `run_attempt`, `main`; DA-1), src/superclaude/cli/engine/registry.py (`validate`) and src/superclaude/cli/engine/cli.py (`tick_command`, so `--module NAME` runs NAME and its needs). `run_attempt` returns the final record today and discards the module's `ModuleOutput`; it must also hand the output to the next module. `validate` rejects a need that names an unknown module, a module whose trigger is not `engine-tick`, itself, or a module later in `MODULES` than the dependent. Dependents that must keep working: `run_check` in src/superclaude/cli/asks/module.py, `module_context` in tests/sweep/test_module_stages.py, tests/engine/fake_modules.py, and the callers of `registry.modules` (`tick_command`, `_status`, `run_tick`). Update tests/engine/test_worker.py, test_registry.py and test_cli.py and add fakes to tests/engine/fake_modules.py.

Acceptance criteria:
- T3.AC1: `ModuleSpec(...)` and `ModuleContext(...)` built the old way still work; `uv run pytest tests/engine tests/sweep/test_module_stages.py tests/asks -q` passes with no change to an existing assertion except where it pins the field list.
- T3.AC2: A new test shows a dependent module receives the `ModuleOutput` of its need in `ctx.upstream` in the same worker run, is not run when the need ended `failed` or was not due (its `state.json` is byte-identical afterwards), and is due in a tick exactly when its need is.
- T3.AC3: A new test shows `--module <need>` runs only the need, and `--module <dependent>` runs both.
- T3.AC4: A new test shows a payload containing a marker string is not present in any `state.json` after the run.
- T3.AC5: `validate` raises `ValueError` for the four rejected cases, and the tick budget counts the dependent's `timeout_s`.
- T3.AC6: tests/engine/test_import_boundaries.py still passes (the engine imports neither the sweep nor the asks package).
Global constraints: Design answers (decided here so each task can stand alone; the owner can overrule any of them at plan review):

- DA-1 Hand-off between modules. `ModuleSpec` (src/superclaude/cli/engine/contract.py) gains `needs: tuple[str, ...] = ()`. `ModuleContext` gains `upstream: Mapping[str, ModuleOutput]`, empty by default. The worker (`main` and `run_attempt` in src/superclaude/cli/engine/worker.py) runs the due modules in registry order and gives a module the `ModuleOutput` of each module it needs, only when that module ended `success` or `degraded`. A module with `needs` is due exactly in a tick where every need was due and ran; its own cadence is not used. `--module NAME` runs NAME and its needs. A payload stays in worker memory and is never written to `state.json`.
- DA-2 Sweep payload. `SweepModule.output` (src/superclaude/cli/sweep/module.py) adds the parsed sweep JSON of this tick's scan to its `ModuleOutput.payload` under the key `sweep`, whether or not a report pair was published (N1), next to the existing `report_path` and `stderr_lines`. On a quiet tick `payload["sweep"]["report_path"]` is the path of the newest pair that exists, the same path `latest.json` is rewritten with (P7).
- DA-3 Quiet tick rule (FU-2). It applies only on the engine tick path (`SweepModule.output`); `superclaude sweep run` and `superclaude asks relay` keep publishing a report pair on every run. A tick is quiet when the fingerprint of the fields in `QUIET_FINGERPRINT_FIELDS` (the `WATCH_CONSUMED_FIELDS` list minus `observed_at` (Task 4 and the Task 5 stability test may shorten it; N5), which changes on every tick) equals the fingerprint stored with the last published pair and that pair is under 30 minutes old. On a quiet tick no `.md` or `.json` pair is written, `latest.json` is still rewritten in place with the `report_path` of the newest pair that exists, and `_trim_history` never removes the newest pair.
- DA-4 The watcher module. Name `coord_watch`, package src/superclaude/cli/coord_watch/, `SPEC.trigger` `engine-tick`, `cadence_s` 300, `timeout_s` 60 (F1), `needs=("sweep",)`, an allowlist of exactly one Orca template (the send) and no git template, registered third in `MODULES` of src/superclaude/cli/engine/registry.py. The tick budget stays inside the engine rule: 100 + 60 + 30 = 190 seconds, below 240 (F1).
- DA-5 Target Run. The watcher sends to the one Run in the sweep payload `scope.runs`. No Run or several Runs: no send, outcome `degraded` with the reason token `run_mismatch`. There is no `set-run` and no `bind` verb.
- DA-6 State and health. The watcher keeps its own data in `watch.json` inside `ctx.state_dir`, written with `write_atomic` from src/superclaude/cli/engine/state.py while the tick lock is held. Its health is the engine's own record: reason tokens `send_refused`, `send_uncertain`, `run_mismatch`, `input_unusable`, `state_invalid`, `watch_degraded`, shown by `superclaude engine status`. There is no `coord-watch` command.
- DA-7 The send. One template: `orchestration send --to run:<id> --type status --subject <text> --body <text> --payload <json> --json`, checked by a `Policy` named `WATCH_SEND` before any process starts. `--from` is added only if X-006 shows Orca needs it. The event id is the first 16 hex characters of SHA-256 over the canonical JSON of root, run, epoch, seq and changes; the first body line is `[SWEEP-CHANGE] <event id>`; the payload carries `source` set to `coord-watch`, `version` set to 1, and the fields of design-spec.md section 8.4: `run`, `epoch`, `seq`, `event_id`, `kinds`, `changes`, `coverage`, `snapshot_observed_at`, and on a replacement `supersedes` and `duplicate_possible` (P4).
- DA-8 Contract Edits (merged-requirements.md section 8). Edits 1, 2, 3, 4, 6 and 9 are made as written, with `superclaude engine status` in place of `superclaude coord-watch status`. Edit 8 is made with the job named as the `coord_watch` module of `superclaude engine tick` and the host sentence "It runs from one owner-approved crontab line." Edit 7 (`set-run`) is not made, because DA-5 removes the verb; one sentence says the watcher takes the Run from the sweep report. Edit 5 is not made (see G7). Edits 2 and 8 name the ask safety net as publisher of the sweep report; both phrases are reworded to say the sweep module of the engine publishes the report that the `coord_watch` module reads in process (P5).
- DA-9 First observation. When `watch.json` is missing, the first usable observation keeps every row in the baseline silently and sends one capped `bootstrap` change holding the outstanding decisions only (rows with `waiting_kind` not null and rule not `terminal_ask`), or nothing when there are none (N3); an invalid file is not a first observation (B2). A missing `watch.json` takes that first-seed rule only when no `watch.json.invalid-*` file sits next to it (N3); when one does, the module starts a new epoch and sends one capped full-state `bootstrap` change (design-spec.md section 7.1 kind `bootstrap`) and nothing else is replayed (F2). When the bootstrap is accepted (state (b)) the module renames every `watch.json.invalid-*` sibling to `watch.json.recovered-<UTC time>` in the same folder (the bytes are kept), so a later loss of `watch.json` takes the first-seed rule and does not bootstrap again; until then the sibling stays (N1). The first-seed and recovery bootstraps are built and sent only from a complete observation (the `complete` result of Task 7, positive proof of design-spec.md section 6.3); on an incomplete tick nothing is seeded or sent and the missing state stays missing (N2). "Capped" means at most 20 lines plus "and N more" (design-spec.md section 8.4) (N4).

Owner gates. None of these is a task; this plan and `/sc:implement` never perform them. Each needs the owner's typed go in chat, and a result is recorded in the runbook table of Task 1, never in a file the owner has to write.

- G1 X-006 live send check: one real `status` message sent by a process that cron starts, outside any Orca session, to a scratch Run. It needs an owner-approved scratch Run and a temporary cron line.
- G2 Host readiness and cron install (FU-4). Preconditions observed on 2026-12-14: the installed `superclaude` on the host has no `engine` command, and the host crontab is managed and rewritten on every boot, so a hand-installed line is lost at the next boot. The owner chose route B at this gate (2026-12-14): "1347 - b for now for testing, once validated then via coder template change, needs issue made on coder project". So for testing the line and a `superclaude` that has `engine` are put on the host by hand, repeated after each boot; after validation the Coder template change carries them, tracked as IronbellyOrg/Coder#634 (G2). The first line is installed with `--module sweep`, so only the sweep runs.
- G3 Enable the wake: remove `--module sweep` from the installed line, only after G1 passed and `superclaude engine status` is healthy; then record live checks LC3 (six quiet ticks, six equal fingerprints) and LC4 (a coordinator handles one `[SWEEP-CHANGE]`).
- G4 Cutover order. The contract text says no session schedules the sweep pass, so the pull request merge, the refresh of the installed `superclaude`, G2 and G3 are one owner-run sequence; the pull request is not merged outside it.
- G5 Retire the coordinator's in-chat recurring prompt (live check LC8): done by the coordinator in its own session, outside this repository.
- G6 Push, pull request and issue writes: only the coordinator, through `/sc:pr-submit --monitor 3`, after the owner agrees.
- G7 Edit 5 (the 3 and 45 minute waits) stays held until live check LC7 passes and the owner confirms open decision OD-2.

Non-goals: the items listed under "Not in this plan" in ./source.md. No task edits anything under `.claude/`; the synced copies are produced by `make sync-dev`.
Start sha: b8d02a2edc61583d3176e108f7b421109794b5d5
Diff against the start snapshot: diff --git a/src/superclaude/cli/engine/contract.py b/src/superclaude/cli/engine/contract.py
index 56e90be2d..596b2044d 100644
--- a/src/superclaude/cli/engine/contract.py
+++ b/src/superclaude/cli/engine/contract.py
@@ -17,8 +17,8 @@ How a module's output becomes a status (the worker applies this; section 4.1 of
 from __future__ import annotations
 
 import time
-from collections.abc import Callable
-from dataclasses import dataclass
+from collections.abc import Callable, Mapping
+from dataclasses import dataclass, field
 from datetime import datetime
 from pathlib import Path
 from typing import Any, Protocol
@@ -46,6 +46,9 @@ class ModuleSpec:
     cadence_s: float
     timeout_s: float
     allowlist: Allowlist
+    # Names of earlier ``engine-tick`` modules whose output this module reads in the same tick. A
+    # module with ``needs`` is due exactly in a tick where every need ran; its own cadence is unused.
+    needs: tuple[str, ...] = ()
 
 
 @dataclass(frozen=True)
@@ -53,6 +56,8 @@ class ModuleContext:
     """What a module gets for one attempt. A module never reads ``Path.cwd()``; the checkout is ``root``.
 
     A child a module starts names the checkout in its arguments (``git -C root``), never ``cwd=root``.
+    ``upstream`` holds the ``ModuleOutput`` of each module in ``ModuleSpec.needs`` that ended ``success``
+    or ``degraded`` in this tick. It lives in worker memory only and is never written to ``state.json``.
     """
 
     now: datetime
@@ -60,6 +65,7 @@ class ModuleContext:
     root: Path  # the resolved checkout
     state_dir: Path
     params: dict[str, Any]
+    upstream: Mapping[str, ModuleOutput] = field(default_factory=dict)
 
 
 @dataclass(frozen=True)
diff --git a/src/superclaude/cli/engine/registry.py b/src/superclaude/cli/engine/registry.py
index 1355ae0aa..8b8da4177 100644
--- a/src/superclaude/cli/engine/registry.py
+++ b/src/superclaude/cli/engine/registry.py
@@ -34,12 +34,29 @@ def validate(specs: Iterable[ModuleSpec]) -> None:
     """Raise ``ValueError`` unless the set fits one tick.
 
     Every tick module needs ``timeout_s < cadence_s``, and the ``timeout_s`` of the
-    ``engine-tick`` modules plus 30 s must be at most 240 s.
+    ``engine-tick`` modules (a module with ``needs`` included) plus 30 s must be at most 240 s.
+    A ``needs`` entry must name another ``engine-tick`` module that comes earlier in the list.
     """
     specs = tuple(specs)
     for spec in specs:
         if spec.trigger not in TRIGGERS:
             raise ValueError(f"module {spec.name}: unknown trigger {spec.trigger!r}")
+    order = {s.name: i for i, s in enumerate(specs)}
+    by_name = {s.name: s for s in specs}
+    for spec in specs:
+        for need in spec.needs:
+            if need == spec.name:
+                raise ValueError(f"module {spec.name}: needs itself")
+            if need not in by_name:
+                raise ValueError(f"module {spec.name}: needs unknown module {need!r}")
+            if by_name[need].trigger != "engine-tick":
+                raise ValueError(
+                    f"module {spec.name}: need {need!r} is not an engine-tick module"
+                )
+            if order[need] > order[spec.name]:
+                raise ValueError(
+                    f"module {spec.name}: need {need!r} comes later in MODULES"
+                )
     tick = [s for s in specs if s.trigger == "engine-tick"]
     for spec in tick:
         if not spec.timeout_s < spec.cadence_s:
diff --git a/src/superclaude/cli/engine/worker.py b/src/superclaude/cli/engine/worker.py
index 7f1dd1806..a00d4c84c 100644
--- a/src/superclaude/cli/engine/worker.py
+++ b/src/superclaude/cli/engine/worker.py
@@ -30,7 +30,7 @@ import sys
 import threading
 import time
 import uuid
-from collections.abc import Callable
+from collections.abc import Callable, Mapping
 from dataclasses import dataclass
 from datetime import datetime
 from pathlib import Path
@@ -120,9 +120,15 @@ def run_attempt(
     deadline_cap: float,
     clock: Callable[[], datetime] = utc_now,
     monotonic: Callable[[], float] = time.monotonic,
+    upstream: Mapping[str, ModuleOutput] | None = None,
+    outputs: dict[str, ModuleOutput] | None = None,
 ) -> ModuleState:
     """One attempt of one module; returns the final record it wrote.
 
+    ``upstream`` is handed to the module as ``ctx.upstream``. When ``outputs`` is given and the attempt
+    ends ``success`` or ``degraded``, the module's ``ModuleOutput`` is stored in it under the module's
+    name, in worker memory only: a payload is never written to ``state.json``.
+
     ``running`` is written before module work. ``ok`` false, an exception, or an exception past the
     module's deadline gives ``failed``; ``ok`` true with a ``reason`` gives ``degraded`` (the reason
     is the ``reason_code``); otherwise ``success``. A module's stdout is discarded and its text never
@@ -143,7 +149,12 @@ def run_attempt(
     write_module_state(path, running)
     deadline = min(monotonic() + spec.timeout_s, deadline_cap)
     ctx = ModuleContext(
-        now=started, deadline=deadline, root=root, state_dir=path.parent, params={}
+        now=started,
+        deadline=deadline,
+        root=root,
+        state_dir=path.parent,
+        params={},
+        upstream=dict(upstream or {}),
     )
     status: str
     reason: str | None
@@ -154,8 +165,12 @@ def run_attempt(
             status, reason = "failed", _token(out.reason, "not_ok")
         elif out.reason is not None:
             status, reason = "degraded", _token(out.reason, "degraded")
+            if outputs is not None:
+                outputs[spec.name] = out
         else:
             status, reason = "success", None
+            if outputs is not None:
+                outputs[spec.name] = out
     except Exception:
         status = "failed"
         reason = "deadline_exceeded" if monotonic() > deadline else "exception"
@@ -202,9 +217,14 @@ def main(argv: list[str] | None = None) -> int:
     }
     root = Path(args.root)
     key = root_key(root)
+    outputs: dict[
+        str, ModuleOutput
+    ] = {}  # worker memory only, never written to state.json
     for item in args.due:
         name, _, flag = item.partition(":")
         spec = specs[name]
+        if any(need not in outputs for need in spec.needs):
+            continue  # a need did not end success or degraded: this module's record stays as it was
         run_attempt(
             spec,
             load_object(spec.module),
@@ -213,6 +233,8 @@ def main(argv: list[str] | None = None) -> int:
             state_home=args.state_home,
             retry=flag == "1",
             deadline_cap=cap,
+            upstream={need: outputs[need] for need in spec.needs},
+            outputs=outputs,
         )
     return 0
 
@@ -312,22 +334,53 @@ def plan_tick(
     Call it only while the tick lock is held: it writes the ``interrupted`` rewrite. Returns
     ``(spec, retry)`` for each due module; ``retry`` is True when the ``retry`` clause alone made it
     due. An unreadable state counts as absent (due) and never stops another module.
+
+    A module with ``needs`` is due exactly when every one of its needs is due in this tick (its own
+    cadence and retry rules are not used) and is never a retry. ``only`` keeps that module and the
+    modules it needs, directly or through other needs; a need's own ``only`` run excludes its
+    dependents, so ``--module <need>`` runs the need alone.
     """
+    wanted = _with_needs(specs, only)
     due: list[tuple[ModuleSpec, bool]] = []
+    due_names: set[str] = set()
     for spec in specs:
-        if spec.trigger != "engine-tick" or (only is not None and spec.name != only):
+        if spec.trigger != "engine-tick" or (
+            wanted is not None and spec.name not in wanted
+        ):
             continue
         path = module_state_path(key, spec.name, state_home)
         state, _problem = read_module_state(path)
         fixed = interrupt_leftover(state, stamp)
         if fixed is not state and fixed is not None:
             write_module_state(path, fixed)
+        if spec.needs:
+            if all(need in due_names for need in spec.needs):
+                due.append((spec, False))
+                due_names.add(spec.name)
+            continue
         clause = is_due(spec, fixed, stamp)
         if clause is not None:
             due.append((spec, clause == "retry"))
+            due_names.add(spec.name)
     return due
 
 
+def _with_needs(specs: list[ModuleSpec], only: str | None) -> set[str] | None:
+    """The names ``--module only`` keeps: ``only`` and everything it needs; None when ``only`` is None."""
+    if only is None:
+        return None
+    by_name = {s.name: s for s in specs}
+    keep: set[str] = set()
+    todo = [only]
+    while todo:
+        name = todo.pop()
+        if name in keep or name not in by_name:
+            continue
+        keep.add(name)
+        todo.extend(by_name[name].needs)
+    return keep
+
+
 def _worker_env(
     env: dict[str, str] | None, root: str | os.PathLike | None = None
 ) -> dict[str, str]:
diff --git a/tests/engine/fake_modules.py b/tests/engine/fake_modules.py
index 4e256b861..f45b280d3 100644
--- a/tests/engine/fake_modules.py
+++ b/tests/engine/fake_modules.py
@@ -186,3 +186,82 @@ for _b in BEHAVIORS:
     globals()[f"M_{_b}"] = Fake(_b)
     globals()[f"S_{_b}"] = spec_for(_b)
 globals()["S_slow_raise"] = spec_for("slow_raise", timeout_s=0.3)
+
+# --- modules that hand output on (issue 1347, Task 3) -------------------------------------------------
+# ``need`` is the module whose output the ``dep`` module reads from ``ctx.upstream``. The payload of
+# ``need`` holds MARKER so a test can show it never reaches a ``state.json``.
+
+MARKER = "payload-marker-7f3a"
+
+
+class Need:
+    def __init__(self, behavior: str) -> None:
+        self.behavior = behavior
+
+    def gather(self, ctx: ModuleContext):
+        (Path(ctx.state_dir) / "pid").write_text(str(os.getpid()))
+
+    def ingest(self, raw, ctx: ModuleContext):
+        return raw
+
+    def process(self, rows, ctx: ModuleContext):
+        return rows
+
+    def output(self, result, ctx: ModuleContext) -> ModuleOutput:
+        if self.behavior == "fail":
+            return ModuleOutput(ok=False, payload=None, reason="need_bad", exit_code=1)
+        reason = "need_degraded" if self.behavior == "degraded" else None
+        return ModuleOutput(
+            ok=True, payload={"marker": MARKER}, reason=reason, exit_code=0
+        )
+
+
+class Dep:
+    """Writes what it saw in ``ctx.upstream`` to ``<state_dir>/seen.json``."""
+
+    def gather(self, ctx: ModuleContext):
+        up = ctx.upstream.get("need")
+        seen = {
+            "keys": sorted(ctx.upstream),
+            "marker": None if up is None else up.payload["marker"],
+        }
+        (Path(ctx.state_dir) / "seen.json").write_text(json.dumps(seen))
+
+    def ingest(self, raw, ctx: ModuleContext):
+        return raw
+
+    def process(self, rows, ctx: ModuleContext):
+        return rows
+
+    def output(self, result, ctx: ModuleContext) -> ModuleOutput:
+        return ModuleOutput(ok=True, payload=None, reason=None, exit_code=0)
+
+
+def need_spec(behavior: str) -> ModuleSpec:
+    return ModuleSpec(
+        name="need",
+        module=f"fake_modules:M_need_{behavior}",
+        trigger="engine-tick",
+        cadence_s=300.0,
+        timeout_s=5.0,
+        allowlist=Allowlist(),
+    )
+
+
+def dep_spec() -> ModuleSpec:
+    return ModuleSpec(
+        name="dep",
+        module="fake_modules:M_dep",
+        trigger="engine-tick",
+        cadence_s=300.0,
+        timeout_s=5.0,
+        allowlist=Allowlist(),
+        needs=("need",),
+    )
+
+
+for _b in ("ok", "fail", "degraded"):
+    globals()[f"M_need_{_b}"] = Need(_b)
+    globals()[f"S_need_{_b}"] = need_spec(_b)
+globals()["M_dep"] = Dep()
+globals()["S_dep"] = dep_spec()
diff --git a/tests/engine/test_registry.py b/tests/engine/test_registry.py
index 5ab15c754..d54138bd2 100644
--- a/tests/engine/test_registry.py
+++ b/tests/engine/test_registry.py
@@ -8,7 +8,7 @@ from superclaude.cli.engine import registry
 from superclaude.cli.engine.contract import Allowlist, ModuleSpec
 
 
-def spec(name, trigger="engine-tick", cadence_s=300.0, timeout_s=100.0):
+def spec(name, trigger="engine-tick", cadence_s=300.0, timeout_s=100.0, needs=()):
     return ModuleSpec(
         name=name,
         module=f"fake.{name}",
@@ -16,6 +16,7 @@ def spec(name, trigger="engine-tick", cadence_s=300.0, timeout_s=100.0):
         cadence_s=cadence_s,
         timeout_s=timeout_s,
         allowlist=Allowlist(),
+        needs=needs,
     )
 
 
@@ -52,6 +53,44 @@ def test_an_unknown_trigger_is_rejected():
         registry.validate([spec("a", trigger="cron")])
 
 
+def test_a_module_may_need_an_earlier_tick_module():
+    registry.validate(
+        [spec("a", timeout_s=100.0), spec("b", timeout_s=60.0, needs=("a",))]
+    )
+
+
+def test_a_need_that_names_an_unknown_module_is_rejected():
+    with pytest.raises(ValueError, match="unknown module"):
+        registry.validate([spec("a", needs=("ghost",))])
+
+
+def test_a_need_that_is_not_an_engine_tick_module_is_rejected():
+    with pytest.raises(ValueError, match="not an engine-tick module"):
+        registry.validate(
+            [spec("asks", trigger="orca-automation"), spec("b", needs=("asks",))]
+        )
+
+
+def test_a_module_that_needs_itself_is_rejected():
+    with pytest.raises(ValueError, match="needs itself"):
+        registry.validate([spec("a", needs=("a",))])
+
+
+def test_a_need_that_comes_later_in_the_list_is_rejected():
+    with pytest.raises(ValueError, match="comes later"):
+        registry.validate([spec("b", needs=("a",)), spec("a")])
+
+
+def test_the_tick_budget_counts_the_timeout_of_a_module_with_needs():
+    registry.validate(
+        [spec("a", timeout_s=100.0), spec("b", timeout_s=110.0, needs=("a",))]
+    )
+    with pytest.raises(ValueError, match="tick budget"):
+        registry.validate(
+            [spec("a", timeout_s=100.0), spec("b", timeout_s=110.5, needs=("a",))]
+        )
+
+
 def test_the_registry_lists_the_two_modules_by_name_only():
     assert registry.MODULES == (
         "superclaude.cli.sweep.module:SPEC",
diff --git a/tests/engine/test_worker.py b/tests/engine/test_worker.py
index ea6e0a2f4..68a40fe39 100644
--- a/tests/engine/test_worker.py
+++ b/tests/engine/test_worker.py
@@ -1388,3 +1388,149 @@ def test_a_relative_state_home_names_one_folder_in_both_processes(
     assert record is not None
     assert result.modules[0]["status"] == record.status == "success"
     assert not (tmp_path / "conflict").exists()
+
+
+# --- a module reads an earlier module's output in the same tick (issue 1347, Task 3) ----------------------
+
+
+def handoff_tick(where, need="ok", **kw):
+    return worker.run_tick(
+        where.root,
+        specs=[fake_modules.need_spec(need), fake_modules.dep_spec()],
+        refs=[f"fake_modules:S_need_{need}", "fake_modules:S_dep"],
+        state_home=where.home,
+        env=ENV,
+        **kw,
+    )
+
+
+def module_state_file(where, name: str) -> Path:
+    return state.module_state_path(where.key, name, where.home)
+
+
+def seen_by_dep(where) -> dict:
+    return json.loads(
+        (module_state_file(where, "dep").parent / "seen.json").read_text()
+    )
+
+
+def test_a_spec_and_a_context_built_the_old_way_still_work(tmp_path):
+    spec = spec_for("ok")
+    ctx = worker.ModuleContext(
+        now=datetime.now(timezone.utc),
+        deadline=time.monotonic() + 1,
+        root=tmp_path,
+        state_dir=tmp_path,
+        params={},
+    )
+
+    assert spec.needs == ()
+    assert dict(ctx.upstream) == {}
+
+
+def test_a_module_with_needs_gets_the_output_of_its_need_in_the_same_worker_run(where):
+    result = handoff_tick(where)
+
+    assert result.status == "ran"
+    assert seen_by_dep(where) == {"keys": ["need"], "marker": fake_modules.MARKER}
+    assert (
+        state.read_module_state(module_state_file(where, "dep"))[0].status == "success"
+    )
+
+
+def test_a_degraded_need_still_hands_its_output_on(where):
+    handoff_tick(where, need="degraded")
+
+    assert seen_by_dep(where)["marker"] == fake_modules.MARKER
+    assert (
+        state.read_module_state(module_state_file(where, "need"))[0].status
+        == "degraded"
+    )
+
+
+def test_a_payload_is_never_written_to_a_state_json(where):
+    handoff_tick(where)
+
+    files = list(where.home.rglob("state.json"))
+    assert len(files) == 2
+    assert all(fake_modules.MARKER not in f.read_text() for f in files)
+
+
+def test_a_need_that_failed_leaves_the_dependent_s_record_byte_identical(where):
+    put_dep = old_success(module_id="dep")
+    state.write_module_state(module_state_file(where, "dep"), put_dep)
+    before = module_state_file(where, "dep").read_bytes()
+
+    result = handoff_tick(where, need="fail")
+
+    assert result.status == "ran"
+    assert (
+        state.read_module_state(module_state_file(where, "need"))[0].status == "failed"
+    )
+    assert module_state_file(where, "dep").read_bytes() == before
+    assert not (module_state_file(where, "dep").parent / "seen.json").exists()
+
+
+def test_a_dependent_is_not_run_when_its_need_is_not_due(where):
+    fresh = iso_utc(datetime.now(timezone.utc))
+    state.write_module_state(
+        module_state_file(where, "need"),
+        old_success(module_id="need", cycle_started_at=fresh, started_at=fresh),
+    )
+
+    result = handoff_tick(where)
+
+    assert result.status == "nothing_due"
+    assert not module_state_file(
+        where, "dep"
+    ).exists()  # an absent record is due by its own rule
+
+
+def test_a_dependent_is_due_exactly_when_its_need_is(where):
+    specs = [fake_modules.need_spec("ok"), fake_modules.dep_spec()]
+    now = datetime.now(timezone.utc)
+
+    both = worker.plan_tick(specs, where.key, where.home, now)
+    assert [(s.name, retry) for s, retry in both] == [("need", False), ("dep", False)]
+
+    fresh = iso_utc(now)
+    state.write_module_state(
+        module_state_file(where, "need"),
+        old_success(module_id="need", cycle_started_at=fresh, started_at=fresh),
+    )
+    state.write_module_state(  # the dependent's own record would be due by cadence and by retry
+        module_state_file(where, "dep"),
+        old_success(module_id="dep", status="failed", reason_code="x"),
+    )
+    assert worker.plan_tick(specs, where.key, where.home, now) == []
+
+
+def test_module_flag_on_the_need_runs_only_the_need(where):
+    specs = [fake_modules.need_spec("ok"), fake_modules.dep_spec()]
+    now = datetime.now(timezone.utc)
+
+    names = [
+        s.name
+        for s, _ in worker.plan_tick(specs, where.key, where.home, now, only="need")
+    ]
+    result = handoff_tick(where, only="need")
+
+    assert names == ["need"]
+    assert result.status == "ran"
+    assert module_state_file(where, "need").exists()
+    assert not module_state_file(where, "dep").exists()
+
+
+def test_module_flag_on_the_dependent_runs_both(where):
+    specs = [fake_modules.need_spec("ok"), fake_modules.dep_spec()]
+    now = datetime.now(timezone.utc)
+
+    names = [
+        s.name
+        for s, _ in worker.plan_tick(specs, where.key, where.home, now, only="dep")
+    ]
+    result = handoff_tick(where, only="dep")
+
+    assert names == ["need", "dep"]
+    assert result.status == "ran"
+    assert seen_by_dep(where)["marker"] == fake_modules.MARKER


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
Dependents of ModuleContext and ModuleOutput not in the diff (codegraph_impact depth 1, rows checked by Read): src/superclaude/cli/asks/module.py (run_check builds ModuleContext without upstream; the default {} applies), src/superclaude/cli/sweep/module.py (ModuleOutput, ModuleContext), tests/sweep/test_module_stages.py (module_context builds ModuleContext without upstream). Callers of registry.modules: tick_command and _status in src/superclaude/cli/engine/cli.py, run_tick in worker.py. Callers of run_attempt: main and the tests; its return value is unchanged.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
