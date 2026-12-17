7cba1fb71064f053a2613daf42e216e669cd759d
Review one task for spec compliance.

Task brief: ## Task 5: Add the tests of the engine module

Depends on: Task 3

Files: `tests/asks/test_module_relay.py` (new). It may import the helpers `an_ask`, `payload_of`, `NOW`, `RUN`, `ROOT` from `tests/asks/test_asks.py` and builds the context with `ModuleContext(now, deadline, root, state_dir, params, upstream)` from `superclaude.cli.engine.contract`, with `upstream={"sweep": ModuleOutput(ok=True, payload={"sweep": <scan>}, reason=None, exit_code=0)}`. Patch `superclaude.cli.coord_watch.target.find_coordinator_run` to return a `relay.Discovery` and `relay.orca_runner` to record argv.

Acceptance criteria:
- `uv run pytest tests/asks/test_module_relay.py -q` passes with a test for each of these: a pending ask is sent once to the coordinator Run, its argv carries `--from ask-relay`, and the next tick sends nothing again; a complete scan records `last_scan_at` in the Run ledger file; a lookup that finds no Run falls back to the one Run of the scan and sends; no Run at all sends nothing and ends `degraded` with `run_mismatch`; a refused send ends `degraded` with `send_failed` and the ask is sent on a later tick; an incomplete scan ends `degraded` with `coverage_unknown`; a missing sweep hand-off ends `failed` with `scan_failed`; too little time left (a deadline under 30 s away) skips the send, leaves the ask's ledger row `open` and ends `success` with a `skipped` count above 0 in the payload; a `LockTimeout` from `relay.send` ends `failed` with `lock_timeout`.
- One test runs `engine.worker.run_attempt` for `asks.module.SPEC` with an upstream sweep `ModuleOutput` and the ledger environment variables pointed at temporary files, and shows the state record ends `success` for a delivered ask and `degraded` with the reason code for a refused send.
- The test file starts no process and makes no live Orca call; it fails if `MODULE.output` is changed to skip `ready` or to ignore `run_id`.

AC ids (source order): T5.AC1, T5.AC2, T5.AC3
Global constraints: ## Constraints

- This is a delta plan on top of the finished package `TASK-WF-planSource-20261215-190732`: only the ask-net parts change. The `coordinator-standing` verb group, the `/sc:handoff` command and the restart and closure rules stay as they are. The `## Revision 2` section of `./source.md` lists the corrections that win over the earlier text of the source.
- A first draft of most source and test changes is already in the working tree (a direct edit made before the order to plan). Each task starts from the files it names, reads them in full, corrects them to its acceptance criteria and adds what is missing; no task throws the draft away wholesale. Because the draft is part of each task's start snapshot, a reviewer reads the named files in full, not only the increment.
- Edit `src/superclaude/`, `tests/` and the documents named in the tasks only. The `.claude/` copies come from `make sync-dev` and are never staged. Use `uv run` for every Python command. Nothing in this plan stages, commits or pushes.
- No task runs a live Orca call, and no task edits the Coder repository or its script `coordinator-ensure`. The removal command is tested with fakes only. No secret is printed or written.
- Text written into an installed primitive (`src/superclaude/core/WORKER-CONTRACT.md`, commands, skills) names installed paths only, never a `src/superclaude/...` path.
- The paid-run case C5 keeps its own copy of the old create argv (`LEGACY_NET_CREATE` in `tests/paid/harness.py`); a new paid case that drives a live engine tick needs a paid run and the owner's go, and is not built here.
- Two failures in `tests/cli/eval/test_claude_process_adapter.py` ("No module named ruff") fail without this branch and are not caused by it; every other failure is a defect.
- The net-status statement, written once and copied word for word by Task 8, Task 10, Task 11 and Task 12: `superclaude asks net-status` prints one JSON object with the keys `engine_module` ("asks"), `legacy_job` ("present", "absent", or null when the Orca list cannot be read), `enabled` (true when any listed job of the name is enabled, false when every listed job is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 600 seconds old or less. It exits 1 for an enabled or unknown-state old job, for a scan older than 10 minutes, for no scan recorded, and for an unreadable list.
- Order of removal, copied by Task 8 and Task 10: the old job is removed with `retire-net` only after the engine build that holds this branch is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.
Start sha: 7cba1fb71064f053a2613daf42e216e669cd759d
Diff against the start snapshot: diff --git a/tests/asks/test_module_relay.py b/tests/asks/test_module_relay.py
new file mode 100644
index 000000000..22acac0f9
--- /dev/null
+++ b/tests/asks/test_module_relay.py
@@ -0,0 +1,241 @@
+"""The ask relay as an engine tick module (issue 1399).
+
+``AsksRelayModule`` runs the work of ``asks relay --send`` on the sweep scan the tick hands it. Every
+test keeps the ledgers under ``tmp_path``, fakes the Orca runner and the coordinator Run lookup, and
+starts no process.
+"""
+
+from __future__ import annotations
+
+import json
+import time
+
+import pytest
+
+from superclaude.cli.asks import module as ask_module
+from superclaude.cli.asks import relay, store
+from superclaude.cli.coord_watch import target as watch_target
+from superclaude.cli.engine import worker
+from superclaude.cli.engine.contract import ModuleContext, ModuleOutput
+from superclaude.cli.engine.state import LockTimeout, read_module_state, root_key
+from superclaude.cli.sweep import ledger as run_ledger
+
+from .test_asks import NOW, RUN, an_ask, payload_of
+
+OTHER = "run_ffffffffffff"
+MODULE = ask_module.MODULE
+ASK_ID = "ask1:S1:rec:u-1#0"
+
+
+@pytest.fixture
+def env(tmp_path, monkeypatch):
+    """Ledgers under tmp_path, a recording Orca runner and a settable coordinator-Run lookup."""
+    asks_file = tmp_path / "state" / "asks.json"
+    run_file = tmp_path / "state" / "run-ledger.json"
+    run_file.parent.mkdir(parents=True)
+    run_file.write_text(
+        json.dumps({"version": 1, "generated_at": "2026-11-08T11:00:00Z", "runs": []})
+    )
+    monkeypatch.setenv("SUPERCLAUDE_ASK_LEDGER", str(asks_file))
+    monkeypatch.setenv("SUPERCLAUDE_RUN_LEDGER", str(run_file))
+    sent: list[list[str]] = []
+    answers = {"orca": (0, json.dumps({"ok": True, "result": {"id": "msg_1"}}))}
+
+    def runner(argv):
+        sent.append(argv)
+        return answers["orca"]
+
+    monkeypatch.setattr(relay, "orca_runner", runner)
+    found = {"v": relay.Discovery("found", run_id=RUN)}
+    monkeypatch.setattr(watch_target, "find_coordinator_run", lambda ctx: found["v"])
+
+    class Env:
+        pass
+
+    e = Env()
+    e.asks_file, e.run_file, e.sent, e.answers, e.found = (
+        asks_file,
+        run_file,
+        sent,
+        answers,
+        found,
+    )
+    e.tmp = tmp_path
+    return e
+
+
+def ctx_of(env, scan, *, seconds_left=100.0, now=NOW, upstream=True):
+    hand_off = (
+        {"sweep": ModuleOutput(True, {"sweep": scan}, None, 0)} if upstream else {}
+    )
+    return ModuleContext(
+        now=now,
+        deadline=time.monotonic() + seconds_left,
+        root=env.tmp,
+        state_dir=env.tmp / "state",
+        params={"ledger_file": env.asks_file, "run_ledger_file": env.run_file},
+        upstream=hand_off,
+    )
+
+
+def run_module(ctx):
+    rows = MODULE.ingest(MODULE.gather(ctx), ctx)
+    return MODULE.output(MODULE.process(rows, ctx), ctx)
+
+
+def sends(env):
+    return [a for a in env.sent if a[:2] == ["orchestration", "send"]]
+
+
+def ask_row(env):
+    return store.read_store(env.asks_file)["asks"][ASK_ID]
+
+
+def test_a_pending_ask_is_sent_once_to_the_coordinator_run_and_not_again(env, tmp_path):
+    scan = payload_of(tmp_path, [an_ask()])
+
+    first = run_module(ctx_of(env, scan))
+    second = run_module(ctx_of(env, scan))
+
+    assert (first.ok, first.reason) == (True, None)
+    assert first.payload["relayed"] == 1
+    [call] = sends(env)
+    assert call[call.index("--to") + 1] == f"run:{RUN}"
+    assert call[call.index("--from") + 1] == "ask-relay"
+    assert second.payload["relayed"] == 0 and len(sends(env)) == 1
+
+
+def test_a_complete_scan_records_last_scan_at_in_the_run_ledger(env, tmp_path):
+    assert run_ledger.last_scan(env.run_file) is None
+
+    run_module(ctx_of(env, payload_of(tmp_path, [])))
+
+    assert run_ledger.last_scan(env.run_file) is not None
+
+
+def test_a_lookup_that_finds_no_run_falls_back_to_the_one_run_of_the_scan(
+    env, tmp_path
+):
+    env.found["v"] = relay.Discovery("missing", message="no coordinator Run")
+    scan = payload_of(tmp_path, [an_ask()])  # scope.runs holds exactly RUN
+
+    out = run_module(ctx_of(env, scan))
+
+    assert (out.ok, out.reason) == (True, None)
+    [call] = sends(env)
+    assert call[call.index("--to") + 1] == f"run:{RUN}"
+
+
+def test_the_coordinator_run_found_by_the_lookup_wins_over_the_run_of_the_scan(
+    env, tmp_path
+):
+    env.found["v"] = relay.Discovery("found", run_id=OTHER)
+    scan = payload_of(tmp_path, [an_ask()])  # the scan names RUN alone
+
+    out = run_module(ctx_of(env, scan))
+
+    assert (out.ok, out.reason) == (True, None)
+    [call] = sends(env)
+    assert call[call.index("--to") + 1] == f"run:{OTHER}"
+    assert ask_row(env)["run_id"] == OTHER
+
+
+def test_no_run_at_all_sends_nothing_and_ends_degraded_run_mismatch(env, tmp_path):
+    env.found["v"] = relay.Discovery("missing", message="no coordinator Run")
+    scan = payload_of(tmp_path, [an_ask()])
+    scan["scope"]["runs"] = [RUN, OTHER]  # two Runs: the scan names none
+
+    out = run_module(ctx_of(env, scan))
+
+    assert (out.ok, out.reason) == (True, ask_module.REASON_RUN)
+    assert sends(env) == []
+
+
+def test_a_refused_send_ends_degraded_send_failed_and_is_sent_on_a_later_tick(
+    env, tmp_path
+):
+    scan = payload_of(tmp_path, [an_ask()])
+    env.answers["orca"] = (1, "")
+
+    refused = run_module(ctx_of(env, scan))
+
+    assert (refused.ok, refused.reason) == (True, ask_module.REASON_SEND)
+    assert refused.payload["failed"] == 1 and ask_row(env)["delivery"] == "uncertain"
+
+    env.answers["orca"] = (0, json.dumps({"ok": True, "result": {"id": "msg_2"}}))
+    later = run_module(ctx_of(env, scan))
+
+    assert (later.reason, later.payload["relayed"]) == (None, 1)
+    assert ask_row(env)["delivery"] == "delivered"
+
+
+def test_an_incomplete_scan_ends_degraded_coverage_unknown(env, tmp_path):
+    scan = payload_of(tmp_path, [an_ask()], unknown=True)
+
+    out = run_module(ctx_of(env, scan))
+
+    assert (out.ok, out.reason) == (True, ask_module.REASON_COVERAGE)
+    assert out.payload["scan"] == "coverage-unknown"
+
+
+def test_a_missing_sweep_hand_off_ends_failed_scan_failed(env):
+    out = run_module(ctx_of(env, {}, upstream=False))
+
+    assert (out.ok, out.reason) == (False, ask_module.REASON_SCAN)
+    assert sends(env) == []
+
+
+def test_too_little_time_skips_the_send_and_leaves_the_ask_open(env, tmp_path):
+    scan = payload_of(tmp_path, [an_ask()])
+
+    out = run_module(
+        ctx_of(env, scan, seconds_left=10.0)
+    )  # under the 30 s a send needs
+
+    assert (out.ok, out.reason) == (True, None)
+    assert out.payload["skipped"] == 1 and out.payload["relayed"] == 0
+    assert sends(env) == []
+    assert ask_row(env)["delivery"] == "open"
+
+
+def test_a_lock_timeout_ends_failed_lock_timeout(env, tmp_path, monkeypatch):
+    def locked_out(*args, **kwargs):
+        raise LockTimeout("busy")
+
+    monkeypatch.setattr(relay, "send", locked_out)
+
+    out = run_module(ctx_of(env, payload_of(tmp_path, [an_ask()])))
+
+    assert (out.ok, out.reason) == (False, ask_module.REASON_LOCK)
+
+
+@pytest.mark.parametrize(
+    ("refuse", "status", "reason"),
+    [(False, "success", None), (True, "degraded", ask_module.REASON_SEND)],
+)
+def test_the_worker_maps_the_output_to_the_state_record(
+    env, tmp_path, refuse, status, reason
+):
+    if refuse:
+        env.answers["orca"] = (1, "")
+    scan = payload_of(tmp_path, [an_ask()])
+    root = env.tmp
+    outputs: dict = {}
+
+    final = worker.run_attempt(
+        ask_module.SPEC,
+        MODULE,
+        key=root_key(root),
+        root=root,
+        state_home=env.tmp / "engine-state",
+        retry=False,
+        deadline_cap=time.monotonic() + 100,
+        upstream={"sweep": ModuleOutput(True, {"sweep": scan}, None, 0)},
+        outputs=outputs,
+    )
+
+    assert (final.status, final.reason_code) == (status, reason)
+    record, _ = read_module_state(
+        worker.module_state_path(root_key(root), "asks", env.tmp / "engine-state")
+    )
+    assert record is not None and record.status == status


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
