e9cb508c87bb28a045c63584e1dd4952d7c64391
Review one task for spec compliance.

Task brief: ## Task 9: Add the wake send, its allowlist and its call-site registration

Depends on: Task 8

This task also needs the runbook of Tasks 1 and 2, which its parity test reads (P10).

Create src/superclaude/cli/coord_watch/policy.py with the `WATCH_SEND` `Policy` (DA-7) and `send_runner` built with `checked_runner` from src/superclaude/cli/asks/policy.py, and src/superclaude/cli/coord_watch/send.py with `send_wake`, which builds the event id, body and payload, calls the fixed 30 second runner (`orca_runner`, `ORCA_TIMEOUT_SECONDS` in src/superclaude/cli/engine/orca.py; the send is skipped when `call_timeout(ctx, 30)` is below 30 and the module then ends `degraded` with the existing reason `send_uncertain`: nothing was sent, the slot is kept and resent next tick) (P2), and returns accepted, refused (the command ran and Orca said no) or uncertain (timeout, no answer, unparseable answer), unlike `orca_send` in src/superclaude/cli/asks/relay.py which folds all of them into one false. Register the new send site in tests/engine/callsites.py, tests/engine/test_callsite_inventory.py, tests/engine/test_callsite_static.py and tests/engine/test_zero_invocation.py, and add a test in tests/engine/test_runbook.py (created in Task 2) that the argv block in docs/developer-guide/sweep-engine-runbook.md (Task 1) matches the `WATCH_SEND` template. If the owner's X-006 result shows `--from` is needed, that is a change to this task's template, made after G1.

Acceptance criteria:
- T9.AC1: Tests show an argv with `--type escalation`, `--to dispatch:x`, an extra flag, or a missing `--json` is rejected by `WATCH_SEND` before any process starts (zero-invocation test).
- T9.AC2: Tests show accepted, refused and uncertain are told apart, using the fake Orca executable pattern of tests/engine/fake_modules.py; the uncertain-by-timeout test patches `ORCA_TIMEOUT_SECONDS` in src/superclaude/cli/engine/orca.py rather than waiting 30 seconds (P2).
- T9.AC3: The inventory tests fail if the send is called outside `WATCH_SEND`, and the runbook parity test passes.
- T9.AC4: `uv run pytest tests/engine tests/coord_watch -q` passes.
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
Start sha: e9cb508c87bb28a045c63584e1dd4952d7c64391
Diff against the start snapshot: diff --git a/src/superclaude/cli/coord_watch/pending.py b/src/superclaude/cli/coord_watch/pending.py
index bdd7819c0..bb1153f81 100644
--- a/src/superclaude/cli/coord_watch/pending.py
+++ b/src/superclaude/cli/coord_watch/pending.py
@@ -34,6 +34,7 @@ from .observation import Observation, Unusable
 from .state import WatchState
 
 ACCEPTED, REFUSED, UNCERTAIN = "accepted", "refused", "uncertain"
+SKIPPED = "skipped"  # no send was started (too little time left): the outcome is send_uncertain
 STATE_INVALID = "state_invalid"
 SEND_REFUSED = "send_refused"
 SEND_UNCERTAIN = "send_uncertain"
@@ -179,6 +180,10 @@ def _accept(s: WatchState, slot: dict[str, Any]) -> WatchState:
 def _after_failure(
     s: WatchState, slot: dict[str, Any], result: str
 ) -> tuple[WatchState, str | None]:
+    if (
+        result == SKIPPED
+    ):  # nothing was started: the slot stays as it is, no duplicate is possible
+        return s, SEND_UNCERTAIN
     slot = {**slot, "attempts": slot["attempts"] + 1}
     if (
         result != REFUSED
diff --git a/src/superclaude/cli/coord_watch/policy.py b/src/superclaude/cli/coord_watch/policy.py
new file mode 100644
index 000000000..b819608ec
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/policy.py
@@ -0,0 +1,45 @@
+"""The one argv the watcher may run (issue 1347, Task 9; DA-7).
+
+``WATCH_SEND`` is the single template of the wake send, checked before any process starts. A Run id is
+the only target; subject, body and payload are free text. ``--from`` is not in the template: it is
+added only if the owner's X-006 live check (the runbook, docs/developer-guide/sweep-engine-runbook.md)
+shows that Orca needs it, and that change belongs to the owner's gate G1.
+
+``send_runner`` checks the argv, then calls ``orca.orca_runner`` as that module names it at the
+moment of the call (so a test that patches ``ORCA_TIMEOUT_SECONDS`` or ``orca_binary_path`` lands).
+"""
+
+from __future__ import annotations
+
+from superclaude.cli.asks.policy import checked_runner
+from superclaude.cli.engine import orca
+from superclaude.cli.engine.allowlist import Policy
+from superclaude.cli.sweep.ledger import RUN_ID_RE
+
+WATCH_SEND = Policy(
+    (
+        (
+            "orchestration",
+            "send",
+            "--to",
+            "<to>",
+            "--type",
+            "status",
+            "--subject",
+            "<subject>",
+            "--body",
+            "<body>",
+            "--payload",
+            "<payload>",
+            "--json",
+        ),
+    ),
+    {
+        "<to>": f"run:{RUN_ID_RE}",
+        "<subject>": r".*",
+        "<body>": r".*",
+        "<payload>": r".*",
+    },
+)
+
+send_runner = checked_runner(WATCH_SEND, lambda: orca.orca_runner)
diff --git a/src/superclaude/cli/coord_watch/send.py b/src/superclaude/cli/coord_watch/send.py
new file mode 100644
index 000000000..1746d4ab4
--- /dev/null
+++ b/src/superclaude/cli/coord_watch/send.py
@@ -0,0 +1,84 @@
+"""The wake send (issue 1347, Task 9; DA-7, P2).
+
+``send_wake`` sends one ``[SWEEP-CHANGE]`` event to the Run's coordinator with ``orca orchestration
+send --type status`` and tells three outcomes apart, unlike ``asks.relay.orca_send``, which folds
+all of them into one false:
+
+* ``ACCEPTED``: the command ran and Orca answered ``ok`` true.
+* ``REFUSED``: the command ran and Orca said no (``ok`` false, with any exit code).
+* ``UNCERTAIN``: no answer to trust: a timeout, a crash, the Orca command missing, or an answer that
+  is not JSON or has no ``ok``. The event may or may not be stored.
+
+The call uses the fixed 30 s runner of ``engine/orca.py``. When the module has less than that left
+before its own deadline, nothing is started and the result is ``SKIPPED``: the slot is kept and the
+same event is sent on the next tick (a send must never be cut by the module deadline, which would
+leave it half done).
+"""
+
+from __future__ import annotations
+
+import json
+import subprocess
+from typing import Any
+
+from superclaude.cli.engine import orca
+from superclaude.cli.engine.allowlist import ArgvRejected
+from superclaude.cli.engine.contract import ModuleContext, call_timeout
+
+from .pending import ACCEPTED, REFUSED, SKIPPED, UNCERTAIN, Sender
+from .policy import send_runner
+
+
+def send_wake(
+    ctx: ModuleContext,
+    run_id: str,
+    subject: str,
+    body: str,
+    payload: dict[str, Any],
+) -> str:
+    """Send one event; return ``ACCEPTED``, ``REFUSED``, ``UNCERTAIN`` or ``SKIPPED``."""
+    wanted = orca.ORCA_TIMEOUT_SECONDS
+    if call_timeout(ctx, wanted) < wanted:
+        return SKIPPED  # not enough time left for a send that cannot be cut short
+    args = [
+        "orchestration",
+        "send",
+        "--to",
+        f"run:{run_id}",
+        "--type",
+        "status",
+        "--subject",
+        subject,
+        "--body",
+        body,
+        "--payload",
+        json.dumps(payload, sort_keys=True, separators=(",", ":")),
+        "--json",
+    ]
+    try:
+        code, out = send_runner(args)
+    except ArgvRejected:
+        raise  # a bug in this file, not a send failure: never retried silently
+    except (OSError, subprocess.SubprocessError):
+        return UNCERTAIN  # no Orca command, or no answer in time
+    try:
+        data = json.loads(out)
+    except ValueError:
+        return UNCERTAIN
+    ok = data.get("ok") if isinstance(data, dict) else None
+    if not isinstance(ok, bool):
+        return UNCERTAIN
+    if not ok:
+        return REFUSED
+    return (
+        ACCEPTED if code == 0 else UNCERTAIN
+    )  # ok true with a failing exit is not trusted
+
+
+def sender(ctx: ModuleContext, run_id: str) -> Sender:
+    """The ``Sender`` of ``pending.tick`` for one module run and one target Run."""
+
+    def send(subject: str, body: str, payload: dict[str, Any]) -> str:
+        return send_wake(ctx, run_id, subject, body, payload)
+
+    return send
diff --git a/tests/coord_watch/test_send.py b/tests/coord_watch/test_send.py
new file mode 100644
index 000000000..8b2c3937e
--- /dev/null
+++ b/tests/coord_watch/test_send.py
@@ -0,0 +1,167 @@
+"""The wake send (issue 1347, Task 9): three outcomes told apart, through a fake Orca executable.
+
+The fake is a small shell script found through ``ORCA_CLI_COMMAND``; it logs its argv and answers by
+the mode in ``FAKE_ORCA_MODE``. The timeout case patches ``ORCA_TIMEOUT_SECONDS`` so no test waits 30 s.
+"""
+
+from __future__ import annotations
+
+import json
+import stat
+import time
+from datetime import datetime, timezone
+
+import pytest
+
+from superclaude.cli.coord_watch import pending, send
+from superclaude.cli.coord_watch.policy import WATCH_SEND
+from superclaude.cli.engine import orca
+from superclaude.cli.engine.allowlist import check
+from superclaude.cli.engine.contract import ModuleContext
+
+RUN = "run_0123456789ab"
+PAYLOAD = {
+    "source": "coord-watch",
+    "version": 1,
+    "event_id": "abcd",
+    "kinds": ["new_row"],
+}
+
+SCRIPT = """#!/bin/sh
+printf '%s\\n' "$@" > "$FAKE_ORCA_LOG"
+case "$FAKE_ORCA_MODE" in
+  accept) echo '{"ok":true,"result":{"id":"msg_1"}}' ;;
+  accept_bad_exit) echo '{"ok":true}'; exit 2 ;;
+  refuse) echo '{"ok":false,"error":{"message":"no such run"}}'; exit 1 ;;
+  refuse_exit_0) echo '{"ok":false}' ;;
+  garbage) echo 'this is not json' ;;
+  no_ok) echo '{"result":{}}' ;;
+  crash) echo 'boom' >&2; exit 3 ;;
+  hang) exec sleep 30 ;;
+esac
+"""
+
+
+@pytest.fixture
+def fake(tmp_path, monkeypatch):
+    exe = tmp_path / "fake-orca"
+    exe.write_text(SCRIPT)
+    exe.chmod(exe.stat().st_mode | stat.S_IXUSR)
+    log = tmp_path / "argv.log"
+    monkeypatch.setenv("ORCA_CLI_COMMAND", str(exe))
+    monkeypatch.setenv("FAKE_ORCA_LOG", str(log))
+
+    def mode(name):
+        monkeypatch.setenv("FAKE_ORCA_MODE", name)
+        return log
+
+    return mode
+
+
+def ctx(tmp_path, left=100.0) -> ModuleContext:
+    return ModuleContext(
+        now=datetime(2026, 12, 14, 10, 0, tzinfo=timezone.utc),
+        deadline=time.monotonic() + left,
+        root=tmp_path,
+        state_dir=tmp_path,
+        params={},
+    )
+
+
+def sent(tmp_path, subject="Sweep change abcd", body="[SWEEP-CHANGE] abcd"):
+    return send.send_wake(ctx(tmp_path), RUN, subject, body, PAYLOAD)
+
+
+def test_an_accepted_send_runs_the_one_template_with_the_event(fake, tmp_path):
+    log = fake("accept")
+
+    assert sent(tmp_path) == pending.ACCEPTED
+
+    argv = log.read_text().splitlines()
+    assert argv[:6] == [
+        "orchestration",
+        "send",
+        "--to",
+        f"run:{RUN}",
+        "--type",
+        "status",
+    ]
+    assert argv[6] == "--subject" and argv[7] == "Sweep change abcd"
+    assert argv[8] == "--body" and argv[9] == "[SWEEP-CHANGE] abcd"
+    assert argv[-3] == "--payload" and argv[-1] == "--json"
+    assert json.loads(argv[-2]) == PAYLOAD
+    assert "--from" not in argv
+    check(WATCH_SEND, argv)  # the same shape the policy allows
+
+
+@pytest.mark.parametrize("mode", ["refuse", "refuse_exit_0"])
+def test_a_clear_no_from_orca_is_refused(fake, tmp_path, mode):
+    fake(mode)
+
+    assert sent(tmp_path) == pending.REFUSED
+
+
+@pytest.mark.parametrize("mode", ["garbage", "no_ok", "crash", "accept_bad_exit"])
+def test_no_answer_to_trust_is_uncertain(fake, tmp_path, mode):
+    fake(mode)
+
+    assert sent(tmp_path) == pending.UNCERTAIN
+
+
+def test_a_send_that_outlives_the_fixed_timeout_is_uncertain(
+    fake, tmp_path, monkeypatch
+):
+    fake("hang")
+    monkeypatch.setattr(orca, "ORCA_TIMEOUT_SECONDS", 0.5)
+    started = time.monotonic()
+
+    assert sent(tmp_path) == pending.UNCERTAIN
+
+    assert time.monotonic() - started < 10  # not the 30 s of the fake's sleep
+
+
+def test_a_missing_orca_command_is_uncertain(tmp_path, monkeypatch):
+    monkeypatch.setenv("ORCA_CLI_COMMAND", str(tmp_path / "no-such-orca"))
+
+    assert sent(tmp_path) == pending.UNCERTAIN
+
+
+def test_the_send_is_skipped_when_less_than_the_fixed_timeout_is_left(fake, tmp_path):
+    log = fake("accept")
+
+    result = send.send_wake(ctx(tmp_path, left=5.0), RUN, "s", "b", PAYLOAD)
+
+    assert result == pending.SKIPPED
+    assert not log.exists()  # no process was started
+
+
+def test_a_skipped_send_keeps_the_slot_and_is_not_marked_as_possibly_stored(tmp_path):
+    from superclaude.cli.coord_watch import state
+    from tests.coord_watch.test_pending import RUN as RUN_ID  # noqa: F401
+    from tests.coord_watch.test_pending import at, obs, row, seed, stored
+
+    folder, root = tmp_path / "state", tmp_path / "root"
+    folder.mkdir()
+    seed(folder, root, row("orca:d1"))
+
+    result = pending.tick(
+        folder,
+        root,
+        obs(300, row("orca:d1"), row("orca:d2")),
+        send=lambda *_: pending.SKIPPED,
+        now=at(300),
+    )
+
+    slot = stored(folder).pending
+    assert result.outcome == pending.SEND_UNCERTAIN
+    assert slot["duplicate_possible"] is False and slot["attempts"] == 0
+    assert state.load(folder).status == "ok"
+
+
+def test_the_sender_binds_the_run_and_the_context(fake, tmp_path):
+    log = fake("accept")
+
+    result = send.sender(ctx(tmp_path), RUN)("s", "b", PAYLOAD)
+
+    assert result == pending.ACCEPTED
+    assert f"run:{RUN}" in log.read_text().splitlines()
diff --git a/tests/engine/test_callsite_inventory.py b/tests/engine/test_callsite_inventory.py
index c42c1a583..6fce104ac 100644
--- a/tests/engine/test_callsite_inventory.py
+++ b/tests/engine/test_callsite_inventory.py
@@ -14,6 +14,7 @@ from __future__ import annotations
 
 import ast
 import json
+import time
 from collections import Counter
 from datetime import datetime, timezone
 from types import SimpleNamespace
@@ -22,7 +23,11 @@ from click.testing import CliRunner
 
 from superclaude.cli.asks import module as ask_module
 from superclaude.cli.asks import net, relay
+from superclaude.cli.coord_watch import policy as watch_policy
+from superclaude.cli.coord_watch import send as watch_send
+from superclaude.cli.engine import orca as engine_orca
 from superclaude.cli.engine.allowlist import check
+from superclaude.cli.engine.contract import ModuleContext
 from superclaude.cli.sweep import ledger
 from superclaude.cli.sweep import module as sweep_module
 from tests.asks.test_sentinel_pins import harness_orca_argvs
@@ -33,16 +38,21 @@ RUN = "run_0123456789ab"
 READ, GIT = ask_module.ASK_READ_ORCA, ask_module.ASK_READ_GIT
 CONTROL, SEND = ask_module.ASK_CONTROL, ask_module.ASK_SEND
 RUN_LEDGER = sweep_module.RUN_LEDGER_ORCA
+WATCH = watch_policy.WATCH_SEND
 POLICIES = {
     "read": READ,
     "git": GIT,
     "control": CONTROL,
     "send": SEND,
     "ledger": RUN_LEDGER,
+    "watch_send": WATCH,
 }
 
 FILES = [*sorted((CLI / "asks").glob("*.py")), CLI / "sweep" / "ledger.py"]
 FILES.append(CLI / "engine" / "orca.py")
+FILES += sorted((CLI / "coord_watch").glob("*.py"))
+# The only two functions that may send: the ask relay and the change watcher's wake.
+SEND_SITES = {("asks/relay.py", "orca_send"), ("coord_watch/send.py", "send_wake")}
 
 # (file, function, callee, number of sites): the policy that function's argv must fit
 CALLS = {
@@ -51,6 +61,7 @@ CALLS = {
     ("asks/relay.py", "discover_project_run", "read_runner", 1): "read",
     ("asks/relay.py", "orca_send", "send_runner", 1): "send",
     ("asks/relay.py", "origin_repo_name", "subprocess.run", 1): "git",
+    ("coord_watch/send.py", "send_wake", "send_runner", 1): "watch_send",
     ("sweep/ledger.py", "_fetch_workers", "_call", 1): "ledger",
     ("sweep/ledger.py", "build_ledger", "_call", 3): "ledger",
 }
@@ -107,7 +118,7 @@ def problems(sites: list[Site]) -> list[str]:
             (p for k, p in CALLS.items() if k[:3] == (s.path, s.func, s.kind)), None
         )
         for argv in s.variants:
-            if "send" in argv and (s.path, s.func) != ("asks/relay.py", "orca_send"):
+            if "send" in argv and (s.path, s.func) not in SEND_SITES:
                 found.append(f"{s.path}:{s.line} sends outside the send policy")
             elif policy is not None:
                 words = argv[1:] if policy == "git" else argv
@@ -164,6 +175,7 @@ def test_the_checked_runners_are_built_over_their_policies_and_the_shared_runner
         "send_runner": "ASK_SEND",
     }
     assert built("asks/commands.py") == {"control_runner": "ASK_CONTROL"}
+    assert built("coord_watch/policy.py") == {"send_runner": "WATCH_SEND"}
     # no check sits inside the shared runner or the ledger code that hands it out
     for path in ("engine/orca.py", "sweep/ledger.py"):
         assert "allowlist" not in (CLI / path).read_text(encoding="utf-8"), path
@@ -224,6 +236,45 @@ def test_the_send_fits_the_send_policy(monkeypatch):
     assert argv[argv.index("--body") + 1] == body
 
 
+def test_the_wake_send_fits_the_watch_policy_and_is_the_only_other_send(
+    monkeypatch, tmp_path
+):
+    seen, runner = recorder(lambda argv: {"ok": True, "result": {"id": "m1"}})
+    monkeypatch.setattr(engine_orca, "orca_runner", runner)
+    ctx = ModuleContext(
+        now=datetime.now(timezone.utc),
+        deadline=time.monotonic() + 100,
+        root=tmp_path,
+        state_dir=tmp_path,
+        params={},
+    )
+
+    result = watch_send.send_wake(
+        ctx, RUN, "Sweep change x", "[SWEEP-CHANGE] x", {"a": 1}
+    )
+
+    assert result == "accepted"
+    [argv] = seen
+    check(WATCH, argv)
+    assert argv[argv.index("--to") + 1] == f"run:{RUN}"
+    for other in (SEND, READ, CONTROL):  # none of the ask policies admits the wake argv
+        assert not shape_ok(other, tuple(argv))
+
+
+def test_a_send_in_another_function_of_the_watcher_fails_the_inventory(tmp_path):
+    base = collect(FILES, CLI)
+    rogue = tmp_path / "rogue.py"
+    rogue.write_text(
+        "def other():\n"
+        "    return send_runner(['orchestration', 'send', '--to', x, '--type', 'status',\n"
+        "        '--subject', s, '--body', b, '--payload', p, '--json'])\n"
+    )
+    out = problems([*base, *sites_in(rogue, "coord_watch/send.py")])
+
+    assert any("sends outside the send policy" in line for line in out)
+    assert any("'other', 'send_runner'" in line for line in out)
+
+
 def test_the_net_calls_fit_the_control_policy():
     def reply(argv):
         return {"ok": True, "result": {"automations": []}}
@@ -334,7 +385,9 @@ def cwd_sites(files, base) -> list[tuple[str, str, str]]:
 
 def test_only_the_workers_spawn_picks_a_working_folder():
     files = [
-        p for d in ("engine", "sweep", "asks") for p in sorted((CLI / d).glob("*.py"))
+        p
+        for d in ("engine", "sweep", "asks", "coord_watch")
+        for p in sorted((CLI / d).glob("*.py"))
     ]
 
     assert len(files) >= CWD_FLOOR
diff --git a/tests/engine/test_callsite_static.py b/tests/engine/test_callsite_static.py
index b3f4813cd..374a87d03 100644
--- a/tests/engine/test_callsite_static.py
+++ b/tests/engine/test_callsite_static.py
@@ -19,12 +19,14 @@ from .test_callsite_inventory import (
     READ,
     RUN_LEDGER,
     SEND,
+    WATCH,
 )
 
 VERBS = {"orchestration", "worktree", "terminal", "automations", "git"}
 ASK_POLICIES = {"read": READ, "control": CONTROL, "send": SEND}
 ASKS = sorted((CLI / "asks").glob("*.py"))
 LEDGER = CLI / "sweep" / "ledger.py"
+WATCHER = sorted((CLI / "coord_watch").glob("*.py"))
 
 
 def argv_literals(source: str) -> list[tuple[int, tuple[str | None, ...]]]:
@@ -48,6 +50,8 @@ def misfits(source: str, family: str) -> list[str]:
     for line, argv in argv_literals(source):
         if family == "ledger":
             fits = shape_ok(RUN_LEDGER, argv)
+        elif family == "watch":
+            fits = shape_ok(WATCH, argv)
         elif argv[0] == "git":
             fits = shape_ok(GIT, argv[1:])
         else:
@@ -66,10 +70,32 @@ def test_every_run_ledger_literal_argv_fits_the_run_ledger_policy():
     assert misfits(LEDGER.read_text(encoding="utf-8"), "ledger") == []
 
 
+def test_every_watcher_literal_argv_fits_the_wake_policy():
+    found = 0
+    for path in WATCHER:
+        source = path.read_text(encoding="utf-8")
+        assert misfits(source, "watch") == [], path.name
+        found += len(argv_literals(source))
+    assert (
+        found == 1
+    )  # the one send of send.py; a second argv literal must be looked at
+
+
+def test_a_watcher_literal_outside_the_wake_policy_is_flagged():
+    send = (CLI / "coord_watch" / "send.py").read_text(encoding="utf-8")
+    worse = (
+        send
+        + '\n\ndef added():\n    return ["orchestration", "worker-stop", "--dispatch", "x"]\n'
+    )
+
+    assert misfits(send, "watch") == []
+    assert len(misfits(worse, "watch")) == 1
+
+
 def test_the_git_call_is_seen_here_and_is_the_only_one():
     gits = [
         (path.name, line, argv)
-        for path in (*ASKS, LEDGER)
+        for path in (*ASKS, LEDGER, *WATCHER)
         for line, argv in argv_literals(path.read_text(encoding="utf-8"))
         if argv[0] == "git"
     ]
diff --git a/tests/engine/test_runbook.py b/tests/engine/test_runbook.py
index f6276725c..573e00ff0 100644
--- a/tests/engine/test_runbook.py
+++ b/tests/engine/test_runbook.py
@@ -6,11 +6,21 @@ The runbook is text for a person; this test ties the cron lines it quotes to the
 
 from __future__ import annotations
 
+import json
 import re
+import shlex
+import time
+from datetime import datetime, timezone
 from pathlib import Path
 
-from superclaude.cli.engine import registry
+import pytest
+
+from superclaude.cli.coord_watch.policy import WATCH_SEND
+from superclaude.cli.coord_watch.send import send_wake
+from superclaude.cli.engine import orca, registry
+from superclaude.cli.engine.allowlist import ArgvRejected, check
 from superclaude.cli.engine.cli import tick_command
+from superclaude.cli.engine.contract import ModuleContext
 
 RUNBOOK = (
     Path(__file__).resolve().parents[2] / "docs/developer-guide/sweep-engine-runbook.md"
@@ -65,6 +75,56 @@ def test_the_module_named_in_stage_one_is_a_registered_tick_module():
     assert name in ticking
 
 
+RUN_ID = "run_0123456789ab"
+
+
+def runbook_argv(info: str) -> list[str]:
+    """The argv words (without the ``orca`` command) of one fenced block, with a real-looking Run id."""
+    block = fenced_block(RUNBOOK.read_text(encoding="utf-8"), info)
+    words = shlex.split(block.replace("<scratch-run-id>", RUN_ID))
+    assert words[0] == "orca"
+    return words[1:]
+
+
+def test_the_x006_send_block_is_the_wake_send_template():
+    argv = runbook_argv("x006-send")
+
+    check(WATCH_SEND, argv)  # raises when the block is not the one allowed template
+    assert "--from" not in argv
+    payload = json.loads(argv[argv.index("--payload") + 1])
+    assert payload["source"] == "coord-watch" and payload["version"] == 1
+    assert argv[argv.index("--body") + 1].splitlines()[0].startswith("[SWEEP-CHANGE]")
+
+
+def test_the_x006_wrong_handle_variant_is_outside_the_template(tmp_path):
+    with pytest.raises(ArgvRejected):
+        check(WATCH_SEND, runbook_argv("x006-wrong-from"))
+
+
+def test_the_runbook_block_and_the_real_send_use_the_same_options(
+    monkeypatch, tmp_path
+):
+    seen = []
+    monkeypatch.setattr(
+        orca, "orca_runner", lambda a: seen.append(a) or (0, '{"ok":true}')
+    )
+    ctx = ModuleContext(
+        now=datetime.now(timezone.utc),
+        deadline=time.monotonic() + 100,
+        root=tmp_path,
+        state_dir=tmp_path,
+        params={},
+    )
+
+    send_wake(ctx, RUN_ID, "s", "[SWEEP-CHANGE] x", {"source": "coord-watch"})
+
+    def options(argv):
+        return [w for w in argv if w.startswith("--")]
+
+    assert options(seen[0]) == options(runbook_argv("x006-send"))
+    assert seen[0][:2] == runbook_argv("x006-send")[:2]
+
+
 def test_the_check_fails_when_the_module_option_is_removed_from_the_command():
     text = RUNBOOK.read_text(encoding="utf-8")
     without_module = command_options(tick_command) - {"--module"}
diff --git a/tests/engine/test_zero_invocation.py b/tests/engine/test_zero_invocation.py
index bf1d6f6e2..897a77bcc 100644
--- a/tests/engine/test_zero_invocation.py
+++ b/tests/engine/test_zero_invocation.py
@@ -16,6 +16,7 @@ from click.testing import CliRunner
 
 from superclaude.cli.asks import commands, relay
 from superclaude.cli.asks.policy import checked_runner
+from superclaude.cli.coord_watch import policy as watch_policy
 from superclaude.cli.engine import orca
 from superclaude.cli.engine.allowlist import ArgvRejected, Policy
 from superclaude.cli.main import main
@@ -29,6 +30,11 @@ SEND_OK = [
     *("--subject", "s", "--body", "b", "--json"),
 ]
 CONTROL_OK = ["automations", "list", "--json"]
+WATCH_OK = [
+    *("orchestration", "send", "--to", f"run:{RUN}", "--type", "status"),
+    *("--subject", "s", "--body", "b", "--payload", '{"source":"coord-watch"}'),
+    "--json",
+]
 
 
 @pytest.fixture
@@ -52,6 +58,7 @@ LIVE = {
     "read": (lambda: relay.read_runner, READ_OK),
     "send": (lambda: relay.send_runner, SEND_OK),
     "control": (lambda: commands.control_runner, CONTROL_OK),
+    "watch": (lambda: watch_policy.send_runner, WATCH_OK),
 }
 
 
@@ -94,6 +101,36 @@ def test_each_runner_refuses_the_argv_of_the_others(started, which):
     assert started == []
 
 
+def _watch_variants():
+    swap = lambda i, v: [*WATCH_OK[:i], v, *WATCH_OK[i + 1 :]]  # noqa: E731
+    return {
+        "type escalation": swap(WATCH_OK.index("status"), "escalation"),
+        "to a dispatch": swap(WATCH_OK.index("--to") + 1, "dispatch:x"),
+        "to a malformed run id": swap(WATCH_OK.index("--to") + 1, "run:x"),
+        "an extra flag": [*WATCH_OK, "--from", "someone"],
+        "an extra flag before json": [*WATCH_OK[:-1], "--from", "someone", "--json"],
+        "no --json": WATCH_OK[:-1],
+        "no --payload": [*WATCH_OK[:-3], "--json"],
+        "a changed verb": swap(1, "check"),
+    }
+
+
+@pytest.mark.parametrize("name", sorted(_watch_variants()))
+def test_the_wake_send_refuses_a_changed_argv_before_any_process_starts(started, name):
+    with pytest.raises(ArgvRejected):
+        watch_policy.send_runner(_watch_variants()[name])
+
+    assert started == []
+
+
+def test_the_wake_send_runner_is_read_at_call_time(monkeypatch):
+    seen = []
+    monkeypatch.setattr(orca, "orca_runner", lambda argv: seen.append(argv) or (0, "w"))
+
+    assert watch_policy.send_runner(WATCH_OK) == (0, "w")
+    assert seen == [WATCH_OK]
+
+
 def test_the_runner_is_read_at_call_time(monkeypatch):
     seen = []
     monkeypatch.setattr(


Codegraph context
index_state: fresh
checked_at: 2026-12-14T13:18:08Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1347
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1347
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): new modules policy.py and send.py are imported by nothing yet except the tests (Task 10 wires them). send.py imports pending.py (Task 8): the diff adds the constant SKIPPED and one branch in pending._after_failure; callers of _after_failure are deliver (two call sites, both in pending.py, in the diff context). tests/engine/callsites.py needed no change: its RUNNERS set already lists send_runner and its word resolver reads the f-string target and the free-text names as placeholders (verified by the inventory test passing on the new site).
Notes for the reviewer: --from is deliberately absent (added only if the owner's X-006 result needs it, gate G1). SKIPPED is the result of send_wake when call_timeout(ctx, ORCA_TIMEOUT_SECONDS) is below ORCA_TIMEOUT_SECONDS; the task text says the module then ends degraded with the existing reason send_uncertain, which pending.tick reports as TickResult.outcome; the module wiring is Task 10.
Test log: .dev/tasks/to-do/TASK-WF-sweepEngineStage-20261214-131253/artifacts/t9-test.log (545 passed: tests/engine and tests/coord_watch). tests/asks and tests/sweep also pass (1415).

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
