5c9e4a97ad6a3eed1025e98a2a5590ed43e5b7d7
Review one task for spec compliance.

Task brief: ## Task 11: Prove the quiet tick and the single wake end to end, offline

Depends on: Task 10

Create tests/engine/test_quiet_tick.py. It runs the real `run_tick` and worker against a temporary checkout, a stub sweep module that serves scripted payloads, the real `coord_watch` module and a fake Orca executable, and checks the table: an unchanged payload twice sends nothing; one new row sends exactly one message whose first body line is `[SWEEP-CHANGE] <event id>`; a refused send is resent first on the next tick with the same event id and then accepted once; an uncertain send is resent with `duplicate_possible` true; a failed sweep tick leaves the watcher's state untouched; a tick run with `--module sweep` never runs the watcher and sends nothing; a class change is confirmed across quiet ticks (N1): the sweep stub serves the same changed rows with advancing `observed_at`, no pair is published, and the watcher sends one wake after the 240 second floor. Every process the run starts is recorded and must match the sweep or watcher allowlist, which shows the tick starts no model. The real sweep publication is covered by Task 5.

Acceptance criteria:
- T11.AC1: `uv run pytest tests/engine/test_quiet_tick.py -q` passes, with one test per scenario above.
- T11.AC2: The quiet scenario asserts zero send calls and zero new files in the sweep output folder; the process record asserts every argv is inside the allowlists.
- T11.AC3: `uv run pytest tests/engine tests/coord_watch -q` passes (the proof named in issue 1347 for the quiet tick and the single wake; the live run stays gate G3).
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
Start sha: 5c9e4a97ad6a3eed1025e98a2a5590ed43e5b7d7
Diff against the start snapshot: diff --git a/tests/engine/fake_modules.py b/tests/engine/fake_modules.py
index 85c312f1b..bd0d1074b 100644
--- a/tests/engine/fake_modules.py
+++ b/tests/engine/fake_modules.py
@@ -269,7 +269,8 @@ globals()["S_dep"] = dep_spec()
 # --- a stand-in for the sweep module (issue 1347, Task 10) ----------------------------------------------
 # Named ``sweep`` so the real ``coord_watch`` module can need it. Its payload holds a complete sweep
 # JSON whose rows come from the JSON file named by SC1347_ROWS_FILE (a list of [row_id, class,
-# waiting_kind] triples), so a test changes what the watcher sees between ticks.
+# waiting_kind] triples, or a dict with ``rows``, an optional ``observed_at`` and an optional ``fail``
+# flag), so a test changes what the watcher sees between ticks.
 
 ROWS_ENV = "SC1347_ROWS_FILE"
 STUB_RUN = "run_0123456789ab"
@@ -281,10 +282,16 @@ class SweepStub:
         from superclaude.cli.engine.clock import iso_utc
         from superclaude.cli.sweep.models import JSON_SCHEMA_VERSION
 
-        triples = json.loads(Path(os.environ[ROWS_ENV]).read_text())
+        script = json.loads(Path(os.environ[ROWS_ENV]).read_text())
+        # a bare list is the rows; a dict may also set ``observed_at`` and ``fail`` (a failed scan)
+        if not isinstance(script, dict):
+            script = {"rows": script}
+        if script.get("fail"):
+            raise RuntimeError("the stand-in sweep was told to fail")
+        triples = script["rows"]
         return {
             "schema_version": JSON_SCHEMA_VERSION,
-            "observed_at": iso_utc(ctx.now),
+            "observed_at": script.get("observed_at") or iso_utc(ctx.now),
             "window": "6h",
             "scope": {"root": str(ctx.root), "runs": [STUB_RUN]},
             "sources": [],
diff --git a/tests/engine/test_quiet_tick.py b/tests/engine/test_quiet_tick.py
new file mode 100644
index 000000000..407ac173d
--- /dev/null
+++ b/tests/engine/test_quiet_tick.py
@@ -0,0 +1,284 @@
+"""The quiet tick and the single wake, end to end and offline (issue 1347, Task 11).
+
+Each test runs the real ``run_tick`` and the real worker process against a temporary checkout. The
+sweep is a stand-in that serves a scripted scan (``fake_modules.S_sweepstub``); ``coord_watch`` is the
+real module; Orca is a fake executable that logs its argv and answers by a mode file. Shims named
+``claude``, ``codex``, ``git``, ``orca`` and ``orca-ide`` sit first on ``PATH`` and log any call, so a
+tick that started a model or any other command would show. The real sweep publication is Task 5.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import sys
+from datetime import datetime, timedelta, timezone
+from pathlib import Path
+
+import pytest
+
+from superclaude.cli.coord_watch.policy import WATCH_SEND
+from superclaude.cli.engine import state
+from superclaude.cli.engine.allowlist import check
+from superclaude.cli.engine.worker import run_tick
+
+from . import fake_modules
+
+HERE = Path(__file__).resolve().parent
+T0 = datetime(2026, 12, 14, 10, 0, 0, tzinfo=timezone.utc)
+SPECS = [fake_modules.S_sweepstub]
+REFS = ["fake_modules:S_sweepstub", "superclaude.cli.coord_watch.module:SPEC"]
+BASE = [["orca:d1", "working", None]]
+NEW_ROW = [*BASE, ["orca:d2", "working", None]]
+ASKING = [*BASE, ["orca:d2", "waiting", "a"]]
+IDLE = [["orca:d1", "idle", None]]
+HEADER = "[SWEEP-CHANGE] "
+
+FAKE_ORCA = f"""#!{sys.executable}
+import json, os, sys
+with open(os.environ["FAKE_ORCA_LOG"], "a") as log:
+    log.write(json.dumps(sys.argv[1:]) + "\\n")
+mode = open(os.environ["FAKE_ORCA_MODE_FILE"]).read().strip()
+if mode == "accept":
+    print('{{"ok":true,"result":{{"id":"m1"}}}}')
+elif mode == "refuse":
+    print('{{"ok":false,"error":{{"message":"no such run"}}}}')
+    sys.exit(1)
+else:
+    print("this is not json")
+"""
+SHIM = '#!/bin/sh\necho "$0 $@" >> "$SHIM_LOG"\n'
+
+
+def at(seconds: int) -> str:
+    return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+class Lab:
+    def __init__(self, tmp_path: Path, monkeypatch) -> None:
+        from superclaude.cli.coord_watch import module as watch_module
+
+        self.specs = [*SPECS, watch_module.SPEC]
+        self.root = (tmp_path / "checkout").resolve()
+        self.root.mkdir()
+        self.xdg = tmp_path / "xdg"
+        self.xdg.mkdir()
+        self.script = tmp_path / "scan.json"
+        self.mode = tmp_path / "mode.txt"
+        self.log = tmp_path / "orca-calls.log"
+        self.shims = tmp_path / "shims.log"
+        exe = tmp_path / "fake-orca"
+        exe.write_text(FAKE_ORCA)
+        exe.chmod(0o755)
+        bin_dir = tmp_path / "bin"
+        bin_dir.mkdir()
+        for name in ("claude", "codex", "git", "orca", "orca-ide"):
+            (bin_dir / name).write_text(SHIM)
+            (bin_dir / name).chmod(0o755)
+        monkeypatch.setenv("SHIM_LOG", str(self.shims))
+        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
+        monkeypatch.setenv(
+            "PYTHONPATH", f"{HERE}{os.pathsep}{os.environ.get('PYTHONPATH', '')}"
+        )
+        monkeypatch.setenv(fake_modules.ROWS_ENV, str(self.script))
+        monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
+        monkeypatch.setenv("FAKE_ORCA_LOG", str(self.log))
+        monkeypatch.setenv("FAKE_ORCA_MODE_FILE", str(self.mode))
+        monkeypatch.syspath_prepend(str(HERE))
+        self.base = datetime.now(timezone.utc)
+        self.k = 0
+
+    def tick(self, rows, *, t: int, mode="accept", only=None, fail=False):
+        """One engine tick whose scan has ``rows`` and was observed ``t`` seconds after T0."""
+        self.k += 1
+        self.script.write_text(
+            json.dumps({"rows": rows, "observed_at": at(t), "fail": fail})
+        )
+        self.mode.write_text(mode)
+        moment = self.base + timedelta(
+            seconds=400 * self.k
+        )  # every module is due again
+        return run_tick(
+            self.root,
+            specs=self.specs,
+            refs=REFS,
+            only=only,
+            state_home=self.xdg,
+            now=lambda: moment,
+        )
+
+    def calls(self) -> list[list[str]]:
+        if not self.log.exists():
+            return []
+        return [json.loads(line) for line in self.log.read_text().splitlines()]
+
+    def sent(self) -> list[dict]:
+        """Each send as ``{subject, body, payload}``."""
+        found = []
+        for argv in self.calls():
+            value = lambda flag: argv[argv.index(flag) + 1]  # noqa: E731
+            found.append(
+                {
+                    "subject": value("--subject"),
+                    "body": value("--body"),
+                    "payload": json.loads(value("--payload")),
+                }
+            )
+        return found
+
+    def folder(self, name: str) -> Path:
+        key = state.root_key(self.root)
+        return state.module_state_path(key, name, self.xdg).parent
+
+    def statuses(self, result) -> dict[str, str]:
+        return {row["name"]: row["status"] for row in result.modules}
+
+
+@pytest.fixture
+def lab(tmp_path, monkeypatch):
+    lab = Lab(tmp_path, monkeypatch)
+    yield lab
+    # the process record: the only command any tick started is the allowed send, never a model
+    assert not lab.shims.exists(), lab.shims.read_text()
+    for argv in lab.calls():
+        check(WATCH_SEND, argv)
+
+
+def test_an_unchanged_scan_twice_sends_nothing_and_publishes_nothing(lab):
+    first = lab.tick(BASE, t=0)
+    second = lab.tick(BASE, t=300)
+
+    assert lab.statuses(first) == {"sweep": "success", "coord_watch": "success"}
+    assert lab.statuses(second) == {"sweep": "success", "coord_watch": "success"}
+    assert lab.calls() == []
+    assert not (
+        lab.root / ".dev"
+    ).exists()  # no sweep output folder, no new file in the checkout
+    assert sorted(p.name for p in lab.root.iterdir()) == []
+
+
+def test_one_new_row_sends_exactly_one_message_with_the_event_id_in_its_first_line(lab):
+    lab.tick(BASE, t=0)
+
+    lab.tick(NEW_ROW, t=300)
+    lab.tick(
+        NEW_ROW, t=600
+    )  # the same scan again: the baseline moved, nothing more to say
+
+    [event] = lab.sent()
+    event_id = event["payload"]["event_id"]
+    assert event["body"].splitlines()[0] == f"{HEADER}{event_id}"
+    assert event["subject"].endswith(event_id)
+    assert [c["row_id"] for c in event["payload"]["changes"]] == ["orca:d2"]
+    assert event["payload"]["kinds"] == ["new_row"]
+    assert event["payload"]["source"] == "coord-watch"
+
+
+def test_a_refused_send_is_resent_first_with_the_same_event_id_and_then_accepted_once(
+    lab,
+):
+    lab.tick(BASE, t=0)
+
+    lab.tick(NEW_ROW, t=300, mode="refuse")
+    after_refusal = lab.sent()
+    lab.tick(NEW_ROW, t=600, mode="accept")
+    lab.tick(NEW_ROW, t=900, mode="accept")
+
+    sent = lab.sent()
+    assert len(after_refusal) == 1 and len(sent) == 2  # accepted once, then silence
+    assert sent[0]["payload"]["event_id"] == sent[1]["payload"]["event_id"]
+    assert sent[0]["body"] == sent[1]["body"]
+
+
+def test_an_uncertain_send_is_resent_with_duplicate_possible_true(lab):
+    lab.tick(BASE, t=0)
+
+    lab.tick(NEW_ROW, t=300, mode="garbage")
+    lab.tick(NEW_ROW, t=600, mode="accept")
+
+    first, second = lab.sent()
+    assert first["payload"]["event_id"] == second["payload"]["event_id"]
+    assert "duplicate_possible" not in first["payload"]
+    assert second["payload"]["duplicate_possible"] is True
+
+
+def test_a_failed_sweep_tick_leaves_the_watchers_state_untouched(lab):
+    lab.tick(BASE, t=0)
+    watch = lab.folder("coord_watch")
+    before = {p.name: p.read_bytes() for p in watch.iterdir()}
+
+    result = lab.tick(ASKING, t=300, fail=True)
+
+    assert lab.statuses(result).get("sweep") == "failed"
+    # the watcher was not run: its folder, its record included, is byte for byte what it was
+    assert {p.name: p.read_bytes() for p in watch.iterdir()} == before
+    assert {"state.json", "watch.json"} <= set(before)
+    assert lab.calls() == []
+
+
+def test_a_tick_run_with_module_sweep_never_runs_the_watcher_and_sends_nothing(lab):
+    lab.tick(BASE, t=0)
+    watch = lab.folder("coord_watch")
+    before = {p.name: p.read_bytes() for p in watch.iterdir()}
+
+    result = lab.tick(ASKING, t=300, only="sweep")
+
+    assert lab.statuses(result) == {"sweep": "success"}
+    assert lab.calls() == []
+    assert {p.name: p.read_bytes() for p in watch.iterdir()} == before
+
+
+def test_a_class_change_is_confirmed_across_quiet_ticks_and_sends_one_wake_after_the_floor(
+    lab,
+):
+    lab.tick(BASE, t=0)
+
+    lab.tick(IDLE, t=60)  # a candidate starts
+    lab.tick(IDLE, t=180)  # 120 s of 240: still quiet
+    assert lab.calls() == []
+    lab.tick(IDLE, t=299)  # one second short of the floor
+    assert lab.calls() == []
+    lab.tick(IDLE, t=300)  # 240 s after the first sighting
+    lab.tick(IDLE, t=600)
+
+    [event] = lab.sent()
+    [change] = event["payload"]["changes"]
+    assert (change["kind"], change["row_id"]) == ("class_changed", "orca:d1")
+    assert change["from"] == {"class": "working"} and change["to"] == {"class": "idle"}
+    assert not (
+        lab.root / ".dev"
+    ).exists()  # the stand-in published no pair, and none was needed
+
+
+def test_a_first_scan_with_an_outstanding_decision_sends_one_capped_bootstrap_of_it(
+    lab,
+):
+    lab.tick(ASKING, t=0)
+    lab.tick(ASKING, t=300)
+
+    [event] = lab.sent()
+    [change] = event["payload"]["changes"]
+    assert change["kind"] == "bootstrap" and change["full_state"] is False
+    assert [r["row_id"] for r in change["rows"]] == ["orca:d2"]  # the decision only
+    assert event["body"].splitlines()[0] == f"{HEADER}{event['payload']['event_id']}"
+
+
+def test_a_refused_first_bootstrap_is_resent_as_the_same_bootstrap_not_as_new_rows(lab):
+    lab.tick(ASKING, t=0, mode="refuse")
+    lab.tick(ASKING, t=300, mode="accept")
+    lab.tick(ASKING, t=600, mode="accept")
+
+    first, second = lab.sent()
+    assert first["payload"]["event_id"] == second["payload"]["event_id"]
+    assert [c["kind"] for c in second["payload"]["changes"]] == ["bootstrap"]
+    assert len(lab.sent()) == 2  # the seed rows were in the baseline from the start
+
+
+def test_every_process_the_ticks_start_is_the_allowed_send_and_none_is_a_model(lab):
+    lab.tick(BASE, t=0)
+    lab.tick(NEW_ROW, t=300)
+
+    calls = lab.calls()
+    assert len(calls) == 1
+    check(WATCH_SEND, calls[0])
+    assert not lab.shims.exists()  # no claude, codex, git, orca or orca-ide was run


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): the diff touches only tests (a new test file and a backward-compatible extension of the stand-in sweep in tests/engine/fake_modules.py: the rows file may now be a dict with rows, observed_at and fail; a bare list still works, as tests/engine/test_cli.py uses). No production file changed in this task.
Notes for the reviewer: run_tick's `now` is only the controller's clock for deciding what is due (each tick passes a moment 400 s later than the last); the module's own time comes from the scripted observed_at, which is what the detector's 240 s floor reads. When the sweep stand-in fails, the engine leaves the watcher's record as it was (worker.py main skips a dependent whose need has no output), so the result row for coord_watch shows the old record; the test compares the watcher's folder bytes before and after instead. The fixture teardown asserts the shim log is absent and every logged orca argv passes WATCH_SEND.
Test log: .dev/tasks/to-do/TASK-WF-sweepEngineStage-20261214-131253/artifacts/t11-test.log (576 passed: tests/engine tests/coord_watch).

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
