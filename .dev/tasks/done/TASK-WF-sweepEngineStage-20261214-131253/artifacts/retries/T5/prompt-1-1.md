6c5a953340778ea680410b789640bbfa64404d66
Review one task for spec compliance.

Task brief: ## Task 5: Publish no report pair on a quiet tick, and record who reads `report_path`

Depends on: Task 4

Implement DA-3 in `SweepModule.output` / `output_step` of src/superclaude/cli/sweep/module.py, using `_publish`, `_publish_latest`, `_trim_history` and `HISTORY_RETENTION_SECONDS` of src/superclaude/cli/sweep/commands.py. The fingerprint and the time of the last published pair are stored in the sweep module's folder (`ctx.state_dir`) with `write_atomic`, imported inside the function that uses it and not at module level, because tests/engine/test_import_boundaries.py (lines 200 to 206) pins the top-level engine imports of src/superclaude/cli/sweep/module.py to `engine.allowlist` and `engine.contract` (P3). Before changing code, write ./artifacts/quiet-consumers.md listing every reader of `report_path` and what it does with a path to an older pair: src/superclaude/cli/asks/relay.py line 102 (reads the report text named by the payload of its own `superclaude sweep run` child, which keeps publishing every run), src/superclaude/cli/observe/sweepfile.py line 301 (shows the path), src/superclaude/cli/sweep/probes.py line 862 (not a reader of the sweep `report_path`: it reads a worker contract's `report_path` (P11)), the `report_path` of `ModuleOutput.payload` in sweep/module.py, and `CONSUMED_FIELDS` in src/superclaude/cli/sweep/contract.py. Add tests/sweep/test_quiet_publication.py.

Acceptance criteria:
- T5.AC1: ./artifacts/quiet-consumers.md names each reader above with the file and line read, and says for each whether a path to an older report breaks it.
- T5.AC2: A test shows two engine-path runs over an unchanged payload write one report pair, rewrite `latest.json` both times, and the second `latest.json` names the first pair, which exists on disk.
- T5.AC3: A test where the clock (`now`) advances between two engine-path runs over an otherwise unchanged payload still writes only one pair (B1).
- T5.AC4: A test shows a changed row, and a pair older than 30 minutes, each write a new pair.
- T5.AC5: A test shows `_trim_history` leaves the newest pair when it is older than the retention time.
- T5.AC6: A test shows that on a quiet tick `payload["sweep"]["observed_at"]` is the new tick's time, not the previous pair's (N1), and `payload["sweep"]["report_path"]` is the newest existing pair's path (P7).
- T5.AC7: A test runs the real `to_json` twice over identical collected state with different `now` and shows equal `QUIET_FINGERPRINT_FIELDS` fingerprints; if it fails, the executor removes the varying field (for example `rows[].notes` or `sources[].unscanned`) from `QUIET_FINGERPRINT_FIELDS` only and records it in ./artifacts/quiet-consumers.md (P8).
- T5.AC8: A test shows `superclaude sweep run` still writes a pair on every run (the relay path is unchanged), and `uv run pytest tests/sweep tests/asks tests/observe tests/engine/test_import_boundaries.py -q` passes (P3).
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
Start sha: 6c5a953340778ea680410b789640bbfa64404d66
Diff against the start snapshot: diff --git a/src/superclaude/cli/sweep/commands.py b/src/superclaude/cli/sweep/commands.py
index 43433da8c..a989f8e25 100644
--- a/src/superclaude/cli/sweep/commands.py
+++ b/src/superclaude/cli/sweep/commands.py
@@ -458,7 +458,24 @@ def _publish_latest(text: str, output_dir: Path) -> str | None:
         os.close(fd)
 
 
-def _trim_history(output_dir: Path, now: datetime, retention: int) -> tuple[str, ...]:
+def _newest_stem(names: list[str]) -> str | None:
+    """The stem (name without extension) of the latest report pair in ``names``, or None."""
+    best: tuple[str, str, int] | None = None
+    stem = None
+    for name in names:
+        match = _HISTORY_NAME.match(name)
+        if match is None:
+            continue
+        number = int(match.group(3)[1:]) if match.group(3) else 1
+        key = (match.group(1), match.group(2), number)
+        if best is None or key > best:
+            best, stem = key, name.rsplit(".", 1)[0]
+    return stem
+
+
+def _trim_history(
+    output_dir: Path, now: datetime, retention: int, keep_newest: bool = False
+) -> tuple[str, ...]:
     """Delete the sweep's own timestamped reports older than ``retention`` seconds.
 
     Only regular files (never a symlink or a folder) directly in ``output_dir`` whose name is
@@ -466,17 +483,26 @@ def _trim_history(output_dir: Path, now: datetime, retention: int) -> tuple[str,
     ``retention`` before ``now``, and a leftover ``.latest.json.<pid>.<ns>.tmp`` or
     ``.latest.json.bak.<pid>.<ns>.tmp`` of a killed run that old by modification time. It never
     removes ``latest.json`` or ``latest.json.bak``. A failed delete adds one stderr line and the
-    others go on.
+    others go on. With ``keep_newest`` the newest report pair (the ``.md`` and ``.json`` of the
+    latest name) is never removed, however old: a quiet engine tick publishes no new pair, so
+    ``latest.json`` still names that one (issue 1347).
     """
     cutoff = now.timestamp() - retention
     try:
         names = sorted(os.listdir(output_dir))
     except OSError as exc:
         return (f"[sweep publish] could not remove old report: {sanitize(exc)}",)
+    newest = _newest_stem(names) if keep_newest else None
     failed: list[str] = []
     for name in names:
         path = output_dir / name
         match = _HISTORY_NAME.match(name)
+        if (
+            match is not None
+            and newest is not None
+            and name.rsplit(".", 1)[0] == newest
+        ):
+            continue
         if match is not None:
             try:
                 stamp = (
diff --git a/src/superclaude/cli/sweep/contract.py b/src/superclaude/cli/sweep/contract.py
index d1ebf0e25..bf3df48de 100644
--- a/src/superclaude/cli/sweep/contract.py
+++ b/src/superclaude/cli/sweep/contract.py
@@ -8,6 +8,9 @@ imports only ``models``, so ``cli/asks/relay.py`` can import it at load time wit
 
 from __future__ import annotations
 
+import hashlib
+import json
+
 # The constant stays defined in ``report``: ``tests/sweep/test_classify.py`` allows ``report.py``
 # to import only ``models`` from this package, so ``report`` cannot import it back from here, and
 # that test is not edited. This is the same object. Follow-up FU-5 (section 11 of the issue 1210 design) moves the definition here.
@@ -59,3 +62,26 @@ WATCH_CONSUMED_FIELDS = (
 # that also varies between two scans of one unchanged state; the pin only says this list is a
 # subset of ``WATCH_CONSUMED_FIELDS`` without ``observed_at``.
 QUIET_FINGERPRINT_FIELDS = tuple(p for p in WATCH_CONSUMED_FIELDS if p != "observed_at")
+
+
+def field_values(data: object, path: str) -> list:
+    """Every value the path points at, in document order; ``[]`` in a step means "each entry"."""
+    nodes: list = [data]
+    for step in path.split("."):
+        found: list = []
+        for node in nodes:
+            if step.endswith("[]"):
+                items = node.get(step[:-2]) if isinstance(node, dict) else None
+                if isinstance(items, list):
+                    found.extend(items)
+            elif isinstance(node, dict) and step in node:
+                found.append(node[step])
+        nodes = found
+    return nodes
+
+
+def fingerprint(data: object, paths: tuple[str, ...] = QUIET_FINGERPRINT_FIELDS) -> str:
+    """The SHA-256 of the values at ``paths``: equal for two scans that differ only elsewhere."""
+    values = {path: field_values(data, path) for path in paths}
+    text = json.dumps(values, sort_keys=True, separators=(",", ":"), default=str)
+    return hashlib.sha256(text.encode("utf-8")).hexdigest()
diff --git a/src/superclaude/cli/sweep/module.py b/src/superclaude/cli/sweep/module.py
index 6f1190111..f3c1a6377 100644
--- a/src/superclaude/cli/sweep/module.py
+++ b/src/superclaude/cli/sweep/module.py
@@ -22,7 +22,7 @@ from __future__ import annotations
 import dataclasses
 import json
 from collections.abc import Callable
-from datetime import datetime
+from datetime import datetime, timezone
 from pathlib import Path
 from typing import Any
 
@@ -36,7 +36,7 @@ from superclaude.cli.engine.contract import (
     ModuleSpec,
 )
 
-from . import commands, probes
+from . import commands, contract, probes
 from .models import SweepContext
 
 REASON_COVERAGE = "coverage_incomplete"
@@ -97,8 +97,13 @@ def output_step(
     checkout: Path,
     now: datetime,
     err: Callable[[str], None],
+    keep_newest: bool = False,
 ) -> tuple[str, bool]:
-    """``render``, ``_publish``, ``to_json``, the JSON pair, ``latest.json`` and the history trim."""
+    """``render``, ``_publish``, ``to_json``, the JSON pair, ``latest.json`` and the history trim.
+
+    ``keep_newest`` (the engine tick) makes the trim keep the newest report pair; ``run`` leaves it
+    off, so its trim call is unchanged.
+    """
     stage = "render"
     latest_written = True
     try:
@@ -122,9 +127,7 @@ def output_step(
                 latest_written = False
                 err(f"[sweep publish] latest file not written: {problem}")
             else:  # the history never shrinks while the current file is stale
-                for line in commands._trim_history(
-                    output_dir, now, commands.HISTORY_RETENTION_SECONDS
-                ):
+                for line in _trim(output_dir, now, keep_newest):
                     err(line)
     except (click.UsageError, probes.BindingError, commands._PublishError):
         raise
@@ -133,6 +136,104 @@ def output_step(
     return payload, latest_written
 
 
+def _trim(output_dir: Path, now: datetime, keep_newest: bool) -> Any:
+    if keep_newest:
+        return commands._trim_history(
+            output_dir, now, commands.HISTORY_RETENTION_SECONDS, keep_newest=True
+        )
+    return commands._trim_history(output_dir, now, commands.HISTORY_RETENTION_SECONDS)
+
+
+# --- the quiet tick (issue 1347, FU-2) ---------------------------------------------------------------
+
+PUBLISH_STATE_NAME = (
+    "publish.json"  # in the module's state folder: what the last pair held
+)
+QUIET_MAX_AGE_S = 1800  # a quiet tick stops being quiet when the last pair is this old
+_STAMP = "%Y-%m-%dT%H:%M:%SZ"
+
+
+def _stamp(moment: datetime) -> str:
+    return moment.astimezone(timezone.utc).strftime(_STAMP)
+
+
+def _read_publish_state(state_dir: Path) -> dict[str, str] | None:
+    try:
+        data = json.loads((state_dir / PUBLISH_STATE_NAME).read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        return None
+    keys = ("fingerprint", "published_at", "report_path")
+    if not isinstance(data, dict) or not all(
+        isinstance(data.get(k), str) for k in keys
+    ):
+        return None
+    return data
+
+
+def _write_publish_state(state_dir: Path, fp: str, now: datetime, report: str) -> None:
+    """Remember what the last pair held. A failure only means the next tick publishes again."""
+    from superclaude.cli.engine.state import (
+        write_atomic,
+    )  # not at module level: import boundary
+
+    try:
+        write_atomic(
+            state_dir / PUBLISH_STATE_NAME,
+            {"fingerprint": fp, "published_at": _stamp(now), "report_path": report},
+        )
+    except OSError:
+        pass
+
+
+def _quiet_report(
+    state: dict[str, str] | None, fp: str | None, now: datetime, output_dir: Path
+) -> Path | None:
+    """The newest pair's report to reuse, or None when this tick must publish a new pair.
+
+    Quiet needs: the same fingerprint as the last published pair, that pair younger than
+    ``QUIET_MAX_AGE_S`` (and not from the future), and its report still on disk in ``output_dir``.
+    """
+    if state is None or fp is None or state["fingerprint"] != fp:
+        return None
+    try:
+        published = datetime.strptime(state["published_at"], _STAMP).replace(
+            tzinfo=timezone.utc
+        )
+    except ValueError:
+        return None
+    age = (now - published).total_seconds()
+    report = Path(state["report_path"])
+    if not 0 <= age < QUIET_MAX_AGE_S or report.parent != output_dir:
+        return None
+    return report if report.is_file() else None
+
+
+def quiet_step(
+    data: dict[str, Any],
+    report: Path,
+    output_dir: Path,
+    now: datetime,
+    err: Callable[[str], None],
+) -> tuple[str, bool]:
+    """A quiet tick: no report pair, ``latest.json`` rewritten in place naming the newest pair."""
+    latest_written = True
+    try:
+        data = {**data, "report_path": str(report)}
+        payload = json.dumps(data)
+        problem = commands._publish_latest(payload + "\n", output_dir)
+        if problem is not None:
+            latest_written = False
+            err(f"[sweep publish] latest file not written: {problem}")
+        else:
+            for line in _trim(output_dir, now, True):
+                err(line)
+    except (click.UsageError, probes.BindingError, commands._PublishError):
+        raise
+    except Exception as exc:
+        raise _wrap("output", exc) from exc
+    return payload, latest_written
+
+
 @dataclasses.dataclass(frozen=True)
 class Gathered:
     """What ``gather`` hands on: the collected input and everything the later stages need."""
@@ -188,14 +289,44 @@ class SweepModule:
         ``True``, else ``latest_not_written`` when the latest file was not written, else None.
         """
         lines: list[str] = []
-        payload, latest_written = output_step(
-            result.result,
-            result.ctx,
-            result.output_dir,
-            result.checkout,
-            result.now,
-            lines.append,
-        )
+        # Only the default folder has a ``latest.json``, so only there can a tick be quiet.
+        default = result.output_dir == (result.checkout / ".dev" / "sweeps").resolve()
+        scan: dict[str, Any] | None = None
+        fp: str | None = None
+        quiet: Path | None = None
+        if default:
+            try:  # a scan that cannot be read for its fingerprint just publishes: output_step reports it
+                scan = commands.to_json(result.result, result.ctx, "")
+                fp = contract.fingerprint(scan)
+                quiet = _quiet_report(
+                    _read_publish_state(ctx.state_dir),
+                    fp,
+                    result.now,
+                    result.output_dir,
+                )
+            except Exception:
+                scan = fp = quiet = None
+        if quiet is not None and scan is not None:
+            payload, latest_written = quiet_step(
+                scan, quiet, result.output_dir, result.now, lines.append
+            )
+        else:
+            payload, latest_written = output_step(
+                result.result,
+                result.ctx,
+                result.output_dir,
+                result.checkout,
+                result.now,
+                lines.append,
+                keep_newest=True,
+            )
+            if default and fp is not None:
+                _write_publish_state(
+                    ctx.state_dir,
+                    fp,
+                    result.now,
+                    str(json.loads(payload).get("report_path")),
+                )
         data = json.loads(payload)
         coverage = data.get("ask_coverage")
         complete = coverage.get("complete") if isinstance(coverage, dict) else None
diff --git a/tests/sweep/test_quiet_publication.py b/tests/sweep/test_quiet_publication.py
new file mode 100644
index 000000000..51397456a
--- /dev/null
+++ b/tests/sweep/test_quiet_publication.py
@@ -0,0 +1,282 @@
+"""A quiet engine tick publishes no new report pair (issue 1347, Task 5; FU-2 of the engine guide).
+
+A tick is quiet when the fingerprint of ``QUIET_FINGERPRINT_FIELDS`` equals the one stored with the
+last published pair and that pair is under 30 minutes old. A quiet tick writes no ``.md`` or ``.json``
+pair, rewrites ``latest.json`` in place with the newest pair's path, and ``_trim_history`` keeps that
+pair. ``superclaude sweep run`` is unchanged: it publishes a pair on every run.
+"""
+# ruff: noqa: F811  (the tests take the imported ``world`` fixture as a parameter)
+
+from __future__ import annotations
+
+import json
+from datetime import timedelta, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.engine.contract import ModuleContext
+from superclaude.cli.sweep import commands, contract
+from superclaude.cli.sweep import module as sweep_module
+
+from .test_module_stages import RUN, run_sweep, world  # noqa: F401  (world is a fixture)
+
+
+def write_session(world, session_id: str, text: str, age_minutes: int = 3):  # noqa: F811
+    stamp = (world.now - timedelta(minutes=age_minutes)).strftime(
+        "%Y-%m-%dT%H:%M:%S.000Z"
+    )
+    record = {
+        "type": "assistant",
+        "uuid": f"uuid-{session_id[-4:]}",
+        "sessionId": session_id,
+        "timestamp": stamp,
+        "message": {"role": "assistant", "content": [{"type": "text", "text": text}]},
+    }
+    world.sweep_root.transcript(
+        session_id=session_id, raw=(json.dumps(record) + "\n").encode("utf-8")
+    )
+
+
+SID_A = "00000000-0000-4000-8000-0000000000a1"
+SID_B = "00000000-0000-4000-8000-0000000000b2"
+
+
+@pytest.fixture
+def session(world):  # noqa: F811
+    write_session(world, SID_A, "Plan is ready.\n\nDECISION NEEDED: Merge it?")
+
+
+@pytest.fixture
+def state_dir(tmp_path) -> Path:
+    return tmp_path / "engine-state" / "sweep"
+
+
+def tick(world, state_dir: Path, at):  # noqa: F811
+    """One engine-path run of the sweep module at ``at`` (stage by stage, as the worker does)."""
+    mod = sweep_module.SweepModule()
+    ctx = ModuleContext(
+        now=at,
+        deadline=0.0,
+        root=world.root,
+        state_dir=state_dir,
+        params={"runs": (RUN,)},
+    )
+    return mod.output(mod.process(mod.ingest(mod.gather(ctx), ctx), ctx), ctx)
+
+
+def pairs(world) -> list[str]:  # noqa: F811
+    return sorted(
+        p.name
+        for p in world.sweeps.iterdir()
+        if p.name.endswith(("-sweep.md", "-sweep.json")) or "-sweep-" in p.name
+    )
+
+
+def latest(world) -> dict:  # noqa: F811
+    return json.loads((world.sweeps / "latest.json").read_text(encoding="utf-8"))
+
+
+def test_two_runs_over_an_unchanged_payload_write_one_pair_and_rewrite_latest_both_times(
+    world,
+    session,
+    state_dir,  # noqa: F811
+):
+    first = tick(world, state_dir, world.now)
+    first_latest = latest(world)
+    second = tick(world, state_dir, world.now + timedelta(seconds=61))
+    second_latest = latest(world)
+
+    assert len(pairs(world)) == 2  # one report and its json
+    assert (
+        first_latest["observed_at"] != second_latest["observed_at"]
+    )  # latest.json was rewritten
+    assert second_latest["report_path"] == first_latest["report_path"]
+    assert Path(second_latest["report_path"]).is_file()
+    assert second.payload["report_path"] == first.payload["report_path"]
+    assert (second.ok, second.reason) == (True, None)
+
+
+def test_a_clock_that_advances_between_two_runs_still_writes_one_pair(
+    world,
+    session,
+    state_dir,  # noqa: F811
+):
+    tick(world, state_dir, world.now)
+    for step in (61, 122, 183):  # three more ticks, each a later ``observed_at``
+        tick(world, state_dir, world.now + timedelta(seconds=step))
+
+    assert len(pairs(world)) == 2
+
+
+def test_on_a_quiet_tick_the_payload_is_this_ticks_scan_and_names_the_newest_pair(
+    world,
+    session,
+    state_dir,  # noqa: F811
+):
+    first = tick(world, state_dir, world.now)
+    at = world.now + timedelta(seconds=61)
+    second = tick(world, state_dir, at)
+
+    one, two = first.payload["sweep"], second.payload["sweep"]
+    assert two["observed_at"] != one["observed_at"]
+    assert two["observed_at"] == at.astimezone(timezone.utc).strftime(
+        "%Y-%m-%dT%H:%M:%SZ"
+    )
+    assert two["report_path"] == one["report_path"]
+    assert Path(two["report_path"]).is_file()
+    assert second.payload["stderr_lines"] == 0
+
+
+def test_a_changed_row_writes_a_new_pair(world, session, state_dir):  # noqa: F811
+    tick(world, state_dir, world.now)
+    write_session(world, SID_B, "All done.\n\nDECISION NEEDED: Ship it?")
+    second = tick(world, state_dir, world.now + timedelta(seconds=61))
+
+    assert len(pairs(world)) == 4
+    assert latest(world)["report_path"] == second.payload["report_path"]
+
+
+def test_a_pair_older_than_30_minutes_writes_a_new_pair(world, session, state_dir):  # noqa: F811
+    tick(world, state_dir, world.now)
+    record = json.loads((state_dir / sweep_module.PUBLISH_STATE_NAME).read_text())
+    old = world.now - timedelta(minutes=31)
+    record["published_at"] = old.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+    (state_dir / sweep_module.PUBLISH_STATE_NAME).write_text(json.dumps(record))
+
+    tick(world, state_dir, world.now + timedelta(seconds=61))
+
+    assert len(pairs(world)) == 4
+
+
+@pytest.mark.parametrize("damage", ["missing", "garbage", "wrong-type"])
+def test_a_publish_record_that_cannot_be_read_writes_a_new_pair(
+    world,
+    session,
+    state_dir,
+    damage,  # noqa: F811
+):
+    tick(world, state_dir, world.now)
+    path = state_dir / sweep_module.PUBLISH_STATE_NAME
+    if damage == "missing":
+        path.unlink()
+    elif damage == "garbage":
+        path.write_text("{not json")
+    else:
+        path.write_text(
+            json.dumps({"fingerprint": 1, "published_at": 2, "report_path": 3})
+        )
+
+    tick(world, state_dir, world.now + timedelta(seconds=61))
+
+    assert len(pairs(world)) == 4
+
+
+def test_a_report_that_was_removed_writes_a_new_pair(world, session, state_dir):  # noqa: F811
+    first = tick(world, state_dir, world.now)
+    Path(first.payload["report_path"]).unlink()
+
+    tick(world, state_dir, world.now + timedelta(seconds=61))
+
+    assert Path(latest(world)["report_path"]).is_file()
+    assert latest(world)["report_path"] != first.payload["report_path"]
+
+
+def stamped(folder: Path, stamp: str, *extensions: str) -> list[Path]:
+    paths = [folder / f"{stamp}-sweep.{ext}" for ext in extensions]
+    for path in paths:
+        path.write_text("{}")
+    return paths
+
+
+def test_trim_history_keeps_the_newest_pair_when_it_is_older_than_the_retention(
+    tmp_path, fixed_now
+):
+    old_pair = stamped(tmp_path, "20200101-000000", "md", "json")
+    newest_pair = stamped(tmp_path, "20200101-000100", "md", "json")
+
+    notes = commands._trim_history(
+        tmp_path, fixed_now, commands.HISTORY_RETENTION_SECONDS, keep_newest=True
+    )
+
+    assert notes == ()
+    assert not any(p.exists() for p in old_pair)
+    assert all(p.exists() for p in newest_pair)
+
+
+def test_trim_history_without_keep_newest_still_removes_every_old_pair(
+    tmp_path, fixed_now
+):
+    pair = stamped(tmp_path, "20200101-000100", "md", "json")
+
+    commands._trim_history(tmp_path, fixed_now, commands.HISTORY_RETENTION_SECONDS)
+
+    assert not any(p.exists() for p in pair)
+
+
+def test_the_newest_pair_is_the_one_with_the_highest_suffix_of_the_latest_second(
+    tmp_path, fixed_now
+):
+    first = stamped(tmp_path, "20200101-000100", "md", "json")
+    second = [
+        tmp_path / "20200101-000100-sweep-2.md",
+        tmp_path / "20200101-000100-sweep-2.json",
+    ]
+    for path in second:
+        path.write_text("{}")
+
+    commands._trim_history(
+        tmp_path, fixed_now, commands.HISTORY_RETENTION_SECONDS, keep_newest=True
+    )
+
+    assert not any(p.exists() for p in first)
+    assert all(p.exists() for p in second)
+
+
+def test_a_quiet_tick_keeps_its_pair_even_when_the_retention_has_passed(
+    world,
+    session,
+    state_dir,
+    monkeypatch,  # noqa: F811
+):
+    monkeypatch.setattr(commands, "HISTORY_RETENTION_SECONDS", 30)
+    first = tick(world, state_dir, world.now)
+
+    tick(world, state_dir, world.now + timedelta(seconds=61))
+
+    assert Path(first.payload["report_path"]).is_file()
+    assert Path(latest(world)["report_path"]).is_file()
+
+
+def test_the_real_to_json_gives_equal_quiet_fingerprints_for_two_scans_at_different_times(
+    world,
+    session,
+    tmp_path,  # noqa: F811
+):
+    one = tick(world, tmp_path / "a", world.now).payload["sweep"]
+    two = tick(world, tmp_path / "b", world.now + timedelta(seconds=61)).payload[
+        "sweep"
+    ]
+
+    assert one["observed_at"] != two["observed_at"]
+    for path in contract.QUIET_FINGERPRINT_FIELDS:
+        assert contract.field_values(one, path) == contract.field_values(two, path), (
+            path
+        )
+    assert contract.fingerprint(one) == contract.fingerprint(two)
+
+
+def test_sweep_run_still_writes_a_pair_on_every_run(world, session):  # noqa: F811
+    for _ in range(2):
+        assert run_sweep(world).exit_code == 0
+
+    assert len(pairs(world)) == 4  # two runs, each a report and its json
+
+
+def test_the_fingerprint_reads_only_the_listed_paths():
+    data = {"window": "6h", "other": 1, "rows": [{"row_id": "a", "evidence": "x"}]}
+
+    changed = {**data, "other": 2, "rows": [{"row_id": "a", "evidence": "y"}]}
+
+    assert contract.fingerprint(data) == contract.fingerprint(changed)
+    assert contract.fingerprint(data) != contract.fingerprint({**data, "window": "4h"})


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
Callers not in the diff (Grep for the word-boundary symbol names, call sites read): commands.run (src/superclaude/cli/sweep/commands.py line 660) calls publish_report -> output_step with keep_newest left at its default, so `sweep run` keeps today's behaviour and its trim call has the old three arguments; tests/sweep/test_module_stages.py patches commands._trim_history with three-argument lambdas on the `run` path only (lines 142 and 159). The readers of report_path are listed in ./artifacts/quiet-consumers.md of the package (asks/relay.py line 102, observe/sweepfile.py line 301). SweepModule.output is called by the engine worker (engine/worker.py run_stages) and by tests.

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
