1c713af61153efc71e19674eafee361fa036d221
Review one task for spec compliance.

Task brief: ## Task 10: Register `coord_watch` as the third engine module

Depends on: Task 9

Create src/superclaude/cli/coord_watch/module.py with `CoordWatchModule` (gather takes `ctx.upstream["sweep"]`; ingest validates it (Task 6); process runs the detector and the pending slot (Tasks 7 and 8); output sends (Task 9) and maps the result to a `ModuleOutput`: sent or quiet is `ok` with no reason; refused is `send_refused`, uncertain is `send_uncertain`, an unusable input is `input_unusable`, an invalid `watch.json` is `state_invalid`, a Run problem is `run_mismatch`, all as reason tokens with `ok` true so the engine records `degraded`; an exception is `failed`) and its frozen `SPEC` (DA-4). Add `"superclaude.cli.coord_watch.module:SPEC"` to `MODULES` in src/superclaude/cli/engine/registry.py after the asks entry. Update tests/engine/test_registry_modules.py (it pins two specs, the order and the tick budget), tests/engine/test_registry.py and tests/engine/test_cli.py, and add tests/coord_watch/test_module.py. Edit `status_command` in src/superclaude/cli/engine/cli.py so the plain-text line for an `engine-tick` module also prints the record's `status` and `reason_code`, and test it in tests/engine/test_cli.py; the `--json` shape stays unchanged (additive only) (B3).

Acceptance criteria:
- T10.AC1: `registry.modules()` returns sweep, asks, coord_watch in that order and `validate` accepts them with a total of 190 seconds (F1).
- T10.AC2: A test shows `engine status --json` lists `coord_watch` with a state record and a health entry, and a refused send leaves the reason token `send_refused` in its record.
- T10.AC3: A plain-text (not `--json`) test shows a successful scan followed by a refused send prints `degraded` and `send_refused` on the `coord_watch` line (B3).
- T10.AC4: A test shows the module starts no process other than the one allowed send, reads no file under the checkout, and never calls `Path.cwd()`.
- T10.AC5: `uv run pytest tests/engine tests/coord_watch tests/sweep tests/asks -q` passes.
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
Start sha: 1c713af61153efc71e19674eafee361fa036d221
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/module.py b/src/superclaude/cli/coord_watch/module.py
new file mode 100644
index 000000000..8da95cb90
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/module.py
@@ -0,0 +1,124 @@
+"""The change watcher as the third engine module (issue 1347, Task 10; DA-4 to DA-6).
+
+``coord_watch`` needs the ``sweep`` module and reads its scan in process, from
+``ctx.upstream["sweep"].payload["sweep"]``; it reads no file under the checkout and never asks for the
+current folder. Its own data is ``watch.json`` in ``ctx.state_dir`` (``state.py``).
+
+The four stages:
+
+* ``gather`` takes the sweep JSON out of the hand-off (None when the sweep left nothing).
+* ``ingest`` validates it (``observation.observe``), comparing the window with the recorded one.
+* ``process`` ends the tick early when the Run cannot be a send target (``run_mismatch``).
+* ``output`` runs one watcher tick (``pending.tick``: detect, state (a), send, state (b)) and maps the
+  result to a ``ModuleOutput``. The send happens there, because it has to sit between the two state
+  writes. Every problem is ``ok`` true with a reason token, so the engine records ``degraded``; an
+  exception ends as ``failed``.
+
+Reason tokens (DA-6), in the order they win: ``state_invalid``, ``send_refused``, ``send_uncertain``
+(also a send skipped for lack of time), ``run_mismatch``, ``input_unusable``, ``watch_degraded``.
+"""
+
+from __future__ import annotations
+
+import functools
+import re
+from typing import Any
+
+from superclaude.cli.engine.allowlist import check
+from superclaude.cli.engine.clock import iso_utc
+from superclaude.cli.engine.contract import (
+    Allowlist,
+    ModuleContext,
+    ModuleOutput,
+    ModuleSpec,
+)
+from superclaude.cli.sweep.ledger import RUN_ID_RE
+
+from . import pending, state
+from .observation import RUN_MISMATCH, Observation, Unusable, observe
+from .policy import WATCH_SEND
+from .send import send_wake
+
+WATCH_DEGRADED = "watch_degraded"
+
+
+def _sender(ctx: ModuleContext) -> pending.Sender:
+    """The send of one tick. The target is the Run named in the event itself, so a resend of an
+    event that is still pending goes where it was first addressed."""
+
+    def send(subject: str, body: str, payload: dict[str, Any]) -> str:
+        return send_wake(ctx, payload["run"], subject, body, payload)
+
+    return send
+
+
+def _reason(obs: Observation | Unusable, result: pending.TickResult) -> str | None:
+    if result.outcome is not None:
+        return result.outcome
+    if isinstance(obs, Unusable):
+        return obs.reason
+    if result.state is not None and result.state.degraded:
+        return WATCH_DEGRADED
+    return None
+
+
+class CoordWatchModule:
+    """``coord_watch`` behind the four-stage contract."""
+
+    def gather(self, ctx: ModuleContext) -> Any:
+        """The sweep's parsed JSON of this tick, or None when the hand-off holds none."""
+        upstream = ctx.upstream.get("sweep")
+        payload = upstream.payload if upstream is not None else None
+        return payload.get("sweep") if isinstance(payload, dict) else None
+
+    def ingest(self, raw: Any, ctx: ModuleContext) -> Observation | Unusable:
+        loaded = state.load(ctx.state_dir)
+        recorded = loaded.state.window if loaded.state is not None else ""
+        return observe(raw, ctx.root, recorded or None)
+
+    def process(self, rows: Observation | Unusable, ctx: ModuleContext) -> Any:
+        """A Run id that could not be a send target is a Run problem, not an input one."""
+        if isinstance(rows, Observation) and not re.fullmatch(RUN_ID_RE, rows.run):
+            return Unusable(RUN_MISMATCH, "run_id")
+        return rows
+
+    def output(
+        self, result: Observation | Unusable, ctx: ModuleContext
+    ) -> ModuleOutput:
+        if isinstance(result, Unusable) and result.reason == RUN_MISMATCH:
+            # no Run to send to: no tick, no state change, no send
+            return ModuleOutput(
+                ok=True,
+                payload={"outcome": RUN_MISMATCH, "event_id": None},
+                reason=RUN_MISMATCH,
+                exit_code=0,
+            )
+        tick = pending.tick(
+            ctx.state_dir,
+            ctx.root,
+            result,
+            send=_sender(ctx),
+            now=iso_utc(ctx.now),
+        )
+        return ModuleOutput(
+            ok=True,
+            payload={"outcome": tick.outcome, "event_id": tick.event_id},
+            reason=_reason(result, tick),
+            exit_code=0,
+        )
+
+
+MODULE = CoordWatchModule()  # what the tick worker loads through ``SPEC.module``
+
+SPEC = ModuleSpec(
+    name="coord_watch",
+    module="superclaude.cli.coord_watch.module:MODULE",
+    trigger="engine-tick",
+    cadence_s=300.0,  # unused: a module with ``needs`` is due in the ticks where the sweep ran
+    timeout_s=60.0,  # 100 (sweep) + 60 + 30 overhead = 190 s of the 240 s tick
+    allowlist=Allowlist(
+        orca=WATCH_SEND.templates,
+        check_orca=functools.partial(check, WATCH_SEND),
+    ),
+    needs=("sweep",),
+)
diff --git a/src/superclaude/cli/engine/cli.py b/src/superclaude/cli/engine/cli.py
index b05327b01..297f08276 100644
--- a/src/superclaude/cli/engine/cli.py
+++ b/src/superclaude/cli/engine/cli.py
@@ -129,4 +129,9 @@ def status_command(root: str | None, as_json: bool) -> None:
             line += (
                 " healthy" if health["healthy"] else f" UNHEALTHY ({health['problem']})"
             )
+        record = row.get("state")
+        if (
+            record is not None
+        ):  # the last attempt's outcome, so a degraded module shows why
+            line += f" status={record['status']} reason_code={record['reason_code']}"
         click.echo(line)
diff --git a/src/superclaude/cli/engine/registry.py b/src/superclaude/cli/engine/registry.py
index 8b8da4177..81c4d88ab 100644
--- a/src/superclaude/cli/engine/registry.py
+++ b/src/superclaude/cli/engine/registry.py
@@ -13,6 +13,7 @@ from .contract import TRIGGERS, ModuleSpec
 MODULES = (
     "superclaude.cli.sweep.module:SPEC",
     "superclaude.cli.asks.module:SPEC",
+    "superclaude.cli.coord_watch.module:SPEC",
 )
 
 TICK_BUDGET_S = 240.0  # the controller kills the worker group at this age
diff --git a/tests/coord_watch/test_module.py b/tests/coord_watch/test_module.py
new file mode 100644
index 000000000..f879ab3e9
--- /dev/null
+++ b/tests/coord_watch/test_module.py
@@ -0,0 +1,255 @@
+"""The ``coord_watch`` module (issue 1347, Task 10): the four stages with a hand-built sweep scan.
+
+The scan is a plain dict in ``ctx.upstream["sweep"].payload["sweep"]``, so no sweep runs. The send is
+the shared Orca runner, patched to record and answer; the engine path of the same module (a real tick
+and ``engine status``) is in ``tests/engine/test_cli.py``.
+"""
+
+from __future__ import annotations
+
+import builtins
+import io
+import json
+import os
+import subprocess
+import time
+from datetime import datetime, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.coord_watch import module, state
+from superclaude.cli.coord_watch.changes import HEALTH_LIMIT
+from superclaude.cli.engine import orca
+from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
+from superclaude.cli.sweep.models import JSON_SCHEMA_VERSION
+
+RUN = "run_0123456789ab"
+NOW = datetime(2026, 12, 14, 10, 0, tzinfo=timezone.utc)
+BASE = [("orca:d1", "working", None)]
+ASKING = [*BASE, ("orca:d2", "waiting", "a")]
+
+
+def scan(root, rows, runs=(RUN,), window="6h"):
+    return {
+        "schema_version": JSON_SCHEMA_VERSION,
+        "observed_at": "2026-12-14T10:00:00Z",
+        "window": window,
+        "scope": {"root": str(root), "runs": list(runs)},
+        "sources": [],
+        "rows": [
+            {
+                "row_id": row_id,
+                "class": cls,
+                "waiting_kind": kind,
+                "rule": "running",
+                "policy": None,
+                "person_started": False,
+                "detail": {"dimensions": {"result": None}},
+                "notes": [],
+            }
+            for row_id, cls, kind in rows
+        ],
+    }
+
+
+@pytest.fixture
+def world(tmp_path, monkeypatch):
+    root = tmp_path / "checkout"
+    root.mkdir()
+    folder = tmp_path / "state"
+    folder.mkdir()
+    calls: list[list[str]] = []
+    answers: list[tuple[int, str]] = []
+
+    def runner(argv):
+        calls.append(list(argv))
+        if answers:
+            return answers.pop(0)
+        return 0, '{"ok":true,"result":{"id":"m1"}}'
+
+    monkeypatch.setattr(orca, "orca_runner", runner)
+
+    def go(data, *, left=100.0, upstream=True):
+        sweep = ModuleOutput(True, {"sweep": data}, None, 0)
+        ctx = ModuleContext(
+            now=NOW,
+            deadline=time.monotonic() + left,
+            root=root,
+            state_dir=folder,
+            params={},
+            upstream={"sweep": sweep} if upstream else {},
+        )
+        mod = module.MODULE
+        return mod.output(mod.process(mod.ingest(mod.gather(ctx), ctx), ctx), ctx)
+
+    return type(
+        "World",
+        (),
+        {
+            "root": root,
+            "folder": folder,
+            "calls": calls,
+            "answers": answers,
+            "go": staticmethod(go),
+            "scan": staticmethod(lambda rows, **kw: scan(root, rows, **kw)),
+        },
+    )
+
+
+def test_a_quiet_seed_is_ok_with_no_reason_and_sends_nothing(world):
+    out = world.go(world.scan(BASE))
+
+    assert (out.ok, out.reason, out.exit_code) == (True, None, 0)
+    assert world.calls == []
+    assert state.load(world.folder).status == "ok"
+
+
+def test_a_change_is_sent_once_to_the_run_of_the_scan_and_the_module_stays_ok(world):
+    world.go(world.scan(BASE))
+
+    out = world.go(world.scan(ASKING))
+
+    assert out.reason is None and out.payload["event_id"]
+    [argv] = world.calls
+    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
+    assert (
+        json.loads(argv[argv.index("--payload") + 1])["event_id"]
+        == out.payload["event_id"]
+    )
+
+
+def test_the_first_refusal_is_ok_and_the_second_in_a_row_is_send_refused(world):
+    world.go(world.scan(BASE))
+    world.answers += [(1, '{"ok":false}'), (1, '{"ok":false}')]
+
+    first = world.go(world.scan(ASKING))
+    second = world.go(world.scan(ASKING))
+
+    assert (first.ok, first.reason) == (True, None)
+    assert (second.ok, second.reason) == (True, "send_refused")
+
+
+def test_an_answer_that_cannot_be_read_is_send_uncertain(world):
+    world.go(world.scan(BASE))
+    world.answers.append((0, "not json"))
+
+    out = world.go(world.scan(ASKING))
+
+    assert (out.ok, out.reason) == (True, "send_uncertain")
+
+
+def test_a_send_skipped_for_lack_of_time_is_send_uncertain_and_starts_nothing(world):
+    world.go(world.scan(BASE))
+
+    out = world.go(world.scan(ASKING), left=5.0)
+
+    assert out.reason == "send_uncertain" and world.calls == []
+    assert (
+        state.load(world.folder).state.pending is not None
+    )  # the slot waits for the next tick
+
+
+@pytest.mark.parametrize(
+    "runs",
+    [(), (RUN, "run_aaaaaaaaaaaa"), ("not-a-run-id",)],
+    ids=["none", "two", "bad"],
+)
+def test_no_single_valid_run_is_run_mismatch_with_no_send_and_no_state(world, runs):
+    out = world.go(world.scan(ASKING, runs=runs))
+
+    assert (out.ok, out.reason) == (True, "run_mismatch")
+    assert world.calls == []
+    assert not (world.folder / state.STATE_NAME).exists()
+
+
+def test_a_scan_that_cannot_be_read_is_input_unusable(world):
+    world.go(world.scan(BASE))
+
+    out = world.go({"schema_version": 999})
+
+    assert (out.ok, out.reason) == (True, "input_unusable")
+    assert world.calls == []
+
+
+def test_a_missing_hand_off_is_input_unusable(world):
+    out = world.go(None, upstream=False)
+
+    assert (out.ok, out.reason) == (True, "input_unusable")
+
+
+def test_a_changed_window_is_input_unusable(world):
+    world.go(world.scan(BASE))
+
+    out = world.go(world.scan(BASE, window="12h"))
+
+    assert out.reason == "input_unusable"
+
+
+def test_an_invalid_state_file_is_state_invalid_and_stays_as_it_was(world):
+    path = world.folder / state.STATE_NAME
+    path.write_bytes(b"[1, 2]")
+
+    out = world.go(world.scan(ASKING))
+
+    assert (out.ok, out.reason) == (True, "state_invalid")
+    assert world.calls == [] and path.read_bytes() == b"[1, 2]"
+
+
+def test_repeated_unreadable_scans_end_degraded_with_a_watch_degraded_event(world):
+    world.go(world.scan(BASE))
+    for _ in range(HEALTH_LIMIT):
+        out = world.go({"schema_version": 999})
+
+    assert (
+        world.calls
+        and "watch_degraded" in world.calls[-1][world.calls[-1].index("--payload") + 1]
+    )
+    assert state.load(world.folder).state.degraded is True
+    assert out.reason in ("input_unusable", "watch_degraded")
+
+
+def test_an_exception_in_a_stage_is_left_to_the_engine_to_record_as_failed(
+    world, monkeypatch
+):
+    def boom(*a, **k):
+        raise RuntimeError("disk gone")
+
+    monkeypatch.setattr(module.pending, "tick", boom)
+
+    with pytest.raises(RuntimeError):
+        world.go(world.scan(BASE))
+
+
+def test_the_module_starts_only_the_allowed_send_reads_nothing_in_the_checkout_and_never_asks_for_cwd(
+    world, monkeypatch
+):
+    world.go(world.scan(BASE))  # the seed, before the spies
+    (world.root / "secret.txt").write_text("secret")
+    inside = str(world.root.resolve()) + os.sep
+    touched: list[str] = []
+
+    def watch(real):
+        def spy(path, *args, **kw):
+            touched.append(os.fspath(path))
+            return real(path, *args, **kw)
+
+        return spy
+
+    def never(*args, **kw):
+        raise AssertionError("a process or the current folder was used")
+
+    real_open = builtins.open
+    monkeypatch.setattr(builtins, "open", watch(real_open))
+    monkeypatch.setattr(io, "open", watch(io.open))
+    for name in ("listdir", "scandir", "lstat", "stat"):
+        monkeypatch.setattr(os, name, watch(getattr(os, name)))
+    for name in ("run", "Popen", "call", "check_call", "check_output"):
+        monkeypatch.setattr(subprocess, name, never)
+    monkeypatch.setattr(os, "getcwd", never)
+    monkeypatch.setattr(Path, "cwd", never)
+
+    out = world.go(world.scan(ASKING))
+
+    assert out.reason is None and len(world.calls) == 1  # the one allowed send
+    assert [p for p in touched if p.startswith(inside)] == []
diff --git a/tests/engine/fake_modules.py b/tests/engine/fake_modules.py
index f45b280d3..85c312f1b 100644
--- a/tests/engine/fake_modules.py
+++ b/tests/engine/fake_modules.py
@@ -265,3 +265,62 @@ for _b in ("ok", "fail", "degraded"):
     globals()[f"S_need_{_b}"] = need_spec(_b)
 globals()["M_dep"] = Dep()
 globals()["S_dep"] = dep_spec()
+
+# --- a stand-in for the sweep module (issue 1347, Task 10) ----------------------------------------------
+# Named ``sweep`` so the real ``coord_watch`` module can need it. Its payload holds a complete sweep
+# JSON whose rows come from the JSON file named by SC1347_ROWS_FILE (a list of [row_id, class,
+# waiting_kind] triples), so a test changes what the watcher sees between ticks.
+
+ROWS_ENV = "SC1347_ROWS_FILE"
+STUB_RUN = "run_0123456789ab"
+
+
+class SweepStub:
+    def gather(self, ctx: ModuleContext):
+        (Path(ctx.state_dir) / "pid").write_text(str(os.getpid()))
+        from superclaude.cli.engine.clock import iso_utc
+        from superclaude.cli.sweep.models import JSON_SCHEMA_VERSION
+
+        triples = json.loads(Path(os.environ[ROWS_ENV]).read_text())
+        return {
+            "schema_version": JSON_SCHEMA_VERSION,
+            "observed_at": iso_utc(ctx.now),
+            "window": "6h",
+            "scope": {"root": str(ctx.root), "runs": [STUB_RUN]},
+            "sources": [],
+            "rows": [
+                {
+                    "row_id": row_id,
+                    "class": cls,
+                    "waiting_kind": kind,
+                    "rule": "running",
+                    "policy": None,
+                    "person_started": False,
+                    "detail": {"dimensions": {"result": None}},
+                    "notes": [],
+                }
+                for row_id, cls, kind in triples
+            ],
+        }
+
+    def ingest(self, raw, ctx: ModuleContext):
+        return raw
+
+    def process(self, rows, ctx: ModuleContext):
+        return rows
+
+    def output(self, result, ctx: ModuleContext) -> ModuleOutput:
+        return ModuleOutput(
+            ok=True, payload={"sweep": result}, reason=None, exit_code=0
+        )
+
+
+globals()["M_sweepstub"] = SweepStub()
+globals()["S_sweepstub"] = ModuleSpec(
+    name="sweep",
+    module="fake_modules:M_sweepstub",
+    trigger="engine-tick",
+    cadence_s=300.0,
+    timeout_s=5.0,
+    allowlist=Allowlist(),
+)
diff --git a/tests/engine/test_cli.py b/tests/engine/test_cli.py
index 34be8bbfd..9a9778285 100644
--- a/tests/engine/test_cli.py
+++ b/tests/engine/test_cli.py
@@ -7,6 +7,7 @@ child process finds it through ``PYTHONPATH``.
 
 from __future__ import annotations
 
+import dataclasses
 import json
 import os
 import subprocess
@@ -21,7 +22,7 @@ from click.testing import CliRunner
 from superclaude.cli.asks import commands as asks_commands
 from superclaude.cli.asks import relay
 from superclaude.cli.engine import registry, schedule, state, worker
-from superclaude.cli.engine.clock import iso_utc, utc_now
+from superclaude.cli.engine.clock import iso_utc, parse_time, utc_now
 from superclaude.cli.main import main
 
 from . import fake_modules
@@ -218,10 +219,16 @@ def status_json(where):
     return json.loads(result.stdout)
 
 
-def test_status_lists_exactly_the_two_modules(where):
+def test_status_lists_exactly_the_three_modules(where):
     body = status_json(where)
 
-    sweep, asks = body["modules"]
+    sweep, asks, watch = body["modules"]
+    assert (watch["name"], watch["trigger"], watch["cadence_s"]) == (
+        "coord_watch",
+        "engine-tick",
+        300,
+    )
+    assert watch["state"] is None and watch["health"]["healthy"] is False
     assert (sweep["name"], sweep["trigger"], sweep["cadence_s"]) == (
         "sweep",
         "engine-tick",
@@ -233,7 +240,7 @@ def test_status_lists_exactly_the_two_modules(where):
         300,
     )
     assert "health" not in asks and "state" not in asks  # no ask-net health in Stage 1
-    assert len(body["modules"]) == 2
+    assert len(body["modules"]) == 3
 
 
 def test_status_writes_nothing_and_takes_no_lock(where, monkeypatch):
@@ -305,6 +312,117 @@ def test_the_text_form_names_each_module(where):
 
     assert "sweep: trigger=engine-tick cadence_s=300 UNHEALTHY" in out
     assert "asks: trigger=orca-automation cadence_s=300\n" in out
+    assert "coord_watch: trigger=engine-tick cadence_s=300 UNHEALTHY" in out
+
+
+# --- the change watcher in a real tick (issue 1347, Task 10) -------------------------------------------
+# The sweep is a stand-in that hands on a complete scan whose rows a test sets; ``coord_watch`` is the
+# real module and its send goes to a fake Orca executable that refuses.
+
+FAKE_ORCA = """#!/bin/sh
+printf '%s\\n' "$@" >> "$FAKE_ORCA_LOG"
+echo '{"ok":false,"error":{"message":"no such run"}}'
+exit 1
+"""
+BASE = [["orca:d1", "working", None]]
+ASKING = [*BASE, ["orca:d2", "waiting", "a"]]
+
+
+@pytest.fixture
+def watcher(where, tmp_path, monkeypatch):
+    monkeypatch.setattr(
+        registry,
+        "MODULES",
+        ("fake_modules:S_sweepstub", "superclaude.cli.coord_watch.module:SPEC"),
+    )
+    rows = tmp_path / "rows.json"
+    exe = tmp_path / "fake-orca"
+    exe.write_text(FAKE_ORCA)
+    exe.chmod(0o755)
+    log = tmp_path / "orca-calls.log"
+    monkeypatch.setenv(fake_modules.ROWS_ENV, str(rows))
+    monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
+    monkeypatch.setenv("FAKE_ORCA_LOG", str(log))
+
+    def see(value):
+        rows.write_text(json.dumps(value))
+
+    def again():
+        """Make both modules due again: their cycle started 400 s earlier."""
+        key = state.root_key(where.root)
+        for name in ("sweep", "coord_watch"):
+            path = state.module_state_path(key, name, where.xdg)
+            record, _ = state.read_module_state(path)
+            earlier = parse_time(record.cycle_started_at) - timedelta(seconds=400)
+            state.write_module_state(
+                path, dataclasses.replace(record, cycle_started_at=iso_utc(earlier))
+            )
+
+    return SimpleNamespace(see=see, again=again, log=log)
+
+
+@pytest.fixture
+def refused(where, watcher):
+    """Three ticks: a seed, a first refused send (still ``success``), a second one (``degraded``)."""
+    watcher.see(BASE)
+    assert tick(where).exit_code == 0
+    watcher.see(ASKING)
+    watcher.again()
+    assert tick(where).exit_code == 0
+    watcher.again()
+    assert tick(where).exit_code == 0
+    return watcher
+
+
+def test_the_watcher_runs_after_the_sweep_and_status_shows_its_record_and_health(
+    where, watcher
+):
+    watcher.see(BASE)
+
+    body = json.loads(tick(where).stdout)
+
+    assert [(r["name"], r["status"]) for r in body["modules"]] == [
+        ("sweep", "success"),
+        ("coord_watch", "success"),
+    ]
+    sweep, watch = (m for m in status_json(where)["modules"] if m["state"])
+    assert watch["name"] == "coord_watch" and watch["state"]["status"] == "success"
+    assert watch["health"] == {"healthy": True, "problem": ""}
+    assert not watcher.log.exists()  # a quiet seed sends nothing
+
+
+def test_a_refused_send_leaves_send_refused_in_the_watcher_record(where, refused):
+    watch = [m for m in status_json(where)["modules"] if m["name"] == "coord_watch"][0]
+
+    assert (watch["state"]["status"], watch["state"]["reason_code"]) == (
+        "degraded",
+        "send_refused",
+    )
+    calls = refused.log.read_text().count("--payload")
+    assert calls == 2  # one send on each of the two ticks, nothing in the seed tick
+
+
+def test_the_text_status_shows_degraded_and_send_refused_on_the_watcher_line(
+    where, refused
+):
+    out = run("status", "--root", str(where.root)).stdout
+
+    [line] = [ln for ln in out.splitlines() if ln.startswith("coord_watch:")]
+    assert "status=degraded" in line and "reason_code=send_refused" in line
+    [sweep] = [ln for ln in out.splitlines() if ln.startswith("sweep:")]
+    assert "status=success reason_code=None" in sweep  # the sweep scan itself went fine
+
+
+def test_the_json_form_of_status_keeps_its_shape(where, refused):
+    for row in status_json(where)["modules"]:
+        assert set(row) <= {
+            "name",
+            "trigger",
+            "cadence_s",
+            "state",
+            "state_problem",
+            "health",
+        }
 
 
 # --- the neighbours of the engine ----------------------------------------------------------------
diff --git a/tests/engine/test_registry.py b/tests/engine/test_registry.py
index d54138bd2..bd25fccd2 100644
--- a/tests/engine/test_registry.py
+++ b/tests/engine/test_registry.py
@@ -91,8 +91,9 @@ def test_the_tick_budget_counts_the_timeout_of_a_module_with_needs():
         )
 
 
-def test_the_registry_lists_the_two_modules_by_name_only():
+def test_the_registry_lists_the_three_modules_by_name_only():
     assert registry.MODULES == (
         "superclaude.cli.sweep.module:SPEC",
         "superclaude.cli.asks.module:SPEC",
+        "superclaude.cli.coord_watch.module:SPEC",
     )
diff --git a/tests/engine/test_registry_modules.py b/tests/engine/test_registry_modules.py
index 0f053e872..2934c06b3 100644
--- a/tests/engine/test_registry_modules.py
+++ b/tests/engine/test_registry_modules.py
@@ -3,25 +3,37 @@
 from __future__ import annotations
 
 from superclaude.cli.asks import module as ask_module
+from superclaude.cli.coord_watch import module as watch_module
+from superclaude.cli.coord_watch.policy import WATCH_SEND
 from superclaude.cli.engine import registry
 from superclaude.cli.engine.contract import ModuleSpec
 from superclaude.cli.sweep import module as sweep_module
 from superclaude.cli.sweep import probes
 
 
-def test_modules_loads_both_specs_in_registry_order():
+def test_modules_loads_the_three_specs_in_registry_order():
     specs = registry.modules()
 
-    assert [s.name for s in specs] == ["sweep", "asks"]
+    assert [s.name for s in specs] == ["sweep", "asks", "coord_watch"]
     assert all(isinstance(s, ModuleSpec) for s in specs)
     assert specs[0] is sweep_module.SPEC
     assert specs[1] is ask_module.SPEC
+    assert specs[2] is watch_module.SPEC
 
 
-def test_validate_accepts_the_two_specs():
+def test_validate_accepts_the_three_specs():
     registry.validate(registry.modules())
 
 
+def test_the_coord_watch_spec_values():
+    spec = watch_module.SPEC
+    assert (spec.trigger, spec.cadence_s, spec.timeout_s) == ("engine-tick", 300, 60.0)
+    assert spec.needs == ("sweep",)
+    assert spec.allowlist.orca == WATCH_SEND.templates
+    assert spec.allowlist.git == ()
+    assert spec.module == "superclaude.cli.coord_watch.module:MODULE"
+
+
 def test_the_sweep_spec_values():
     spec = sweep_module.SPEC
     assert (spec.trigger, spec.cadence_s, spec.timeout_s) == ("engine-tick", 300, 100.0)
@@ -47,7 +59,16 @@ def test_the_asks_timeout_is_the_precheck_limit_of_the_automation():
     assert ask_module.SPEC.timeout_s == net.PRECHECK_TIMEOUT_S
 
 
-def test_only_the_sweep_counts_against_the_tick_budget():
+def test_the_sweep_and_the_watcher_count_against_the_tick_budget_as_190_seconds():
     tick = [s for s in registry.modules() if s.trigger == "engine-tick"]
-    assert [s.name for s in tick] == ["sweep"]
-    assert sum(s.timeout_s for s in tick) + registry.TICK_OVERHEAD_S == 130.0
+    assert [s.name for s in tick] == ["sweep", "coord_watch"]
+    total = sum(s.timeout_s for s in tick) + registry.TICK_OVERHEAD_S
+    assert total == 190.0 <= registry.TICK_BUDGET_S
+
+
+def test_the_watcher_loads_its_module_object_by_the_name_of_its_spec():
+    import importlib
+
+    name, _, attr = watch_module.SPEC.module.partition(":")
+
+    assert getattr(importlib.import_module(name), attr) is watch_module.MODULE


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): new module.py is imported only by registry.modules() (by name string) and the tests. engine/cli.py status_command is called by the click group; its JSON form is unchanged (the text line only gains a suffix). registry.MODULES gains one entry; dependents of MODULES are registry.modules() (callers: engine/cli.py tick_command and _status) and the tests named in the diff; the existing tests that pinned two modules were updated in the diff.
Design notes for the reviewer: (1) The send runs inside pending.tick, which sits between the two state writes, so the "output sends" step of the task text is implemented as output calling tick; process only turns a Run id that could not be a send target into run_mismatch (T9 review advisory gap 1). (2) The send target is payload["run"], the Run named in the event itself, so a resend of a pending event goes where it was first addressed. (3) The first refused send is not a reason (pending.py: two refusals in a row give send_refused), so the task's "a refused send leaves send_refused in its record" holds from the second tick; the tests show both. (4) An unusable input with an existing slot still resends the slot (pending.tick does that first). (5) tests/engine/fake_modules.py gets a stand-in sweep named "sweep" (S_sweepstub) for the real-tick tests; the real coord_watch module and a fake Orca executable are used in them. (6) help text of `engine tick --module` is untouched (out of scope).
Test log: .dev/tasks/to-do/TASK-WF-sweepEngineStage-20261214-131253/artifacts/t10-test.log (1981 passed: tests/engine tests/coord_watch tests/sweep tests/asks).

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
