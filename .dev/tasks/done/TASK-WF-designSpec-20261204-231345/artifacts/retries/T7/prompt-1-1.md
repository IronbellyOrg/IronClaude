1d8d9fb9b7abef46e4ed25c92f3dcd68d1485e9d
Review one task for spec compliance.

Task brief: ## Task 7: Add the rerun evidence capture helpers

Source section 3.6 (U1-R11). In `tests/paid/harness.py` add helpers that save, into the evidence folder, `titles/<label>-worker-list.json` and `titles/<label>-worker-show-<dispatch>.json` (labels `at-ask` and `at-end`, built with `self.orca.call("orchestration", "worker-list", "--run", run_id)` then one `worker-show --dispatch <id>` per row), and `sweeps/default/` and `sweeps/run/` (plain subprocess `uv run --project <repo> superclaude sweep run --root <repo> --output <repo>/.dev/sweeps/paid-run-default`, and the same with `--run <run id>` and `--output <repo>/.dev/sweeps/paid-run-run`), each recording stdout and the exit code. A failed capture is recorded and never raised: `Orca.call` raises `HarnessError` on a non-zero exit or `ok` not true, and the case wrapper turns that into a halted suite that skips C5 and C6, so each title capture catches `HarnessError`, writes `failed` plus the error message into its file, and the sweep captures record a non-zero exit with its stderr. Wire the calls into `tests/paid/test_terminal_asks_real.py` at the C4 ask and end points, and add one line per first-time gate (C1 nudge and answer, C2 still pending, C4 one row, C5 `find_runs`, C6 settlement) to the case notes.

Acceptance criteria:
T7.AC1: A free command-runner fixture test in `tests/paid/test_harness.py` checks both sweep command lines, that the `--output` folders sit under `.dev/sweeps/`, that a non-zero exit is recorded with its stderr and not raised, and that the title files `titles/at-ask-worker-list.json` and `titles/at-end-worker-show-<dispatch>.json` are created from a stub `Orca.call`.
T7.AC2: A second free fixture makes the stub `Orca.call` raise `HarnessError` and checks the file holds `failed` with the message and `suite.halted` stays empty.
T7.AC3: A free test checks each first-time-gate note line is written by the helper that owns it.
T7.AC4: Both Orca verbs used are on the sweep allow list (`worker-list`, `worker-show` in `src/superclaude/cli/sweep/probes.py`) and the helpers make no model call.
T7.AC5: `uv run pytest tests/paid -q` passes.
Global constraints: - Scope is the three units of `./source.md` (design sections 1 to 8): U1 touches `tests/paid/` only, U2 touches `tests/skills/` plus skill and command text under `src/superclaude/`, U3 touches `src/superclaude/cli/sweep/` and starts only after the gate of Task 17 says go.
- Each unit is one pull request on its own branch from `origin/integration`: U1 is Tasks 1 to 14 and Task 17, U2 is Tasks 15 and 16, U3 is Tasks 18 to 21 and is branched only after U1 is merged. The coordinator creates or names each branch before its unit starts; the executor commits nothing outside the named branch and opens no pull request. U2's edits are never committed onto the U1 branch. Task 17 runs on the U1 branch again.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/asks/store.py`, `src/superclaude/cli/asks/commands.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/cli/sweep/asks.py` are not changed (source section 2.3). Edit skill and command text under `src/superclaude/` only, never under `.claude/`.
- Everything except Task 17 is free: no model call, no spend. Task 17 is the one paid rerun (about 10 USD, under the caps in `tests/paid/budget.py`) and needs both switches, `--paid-run` and `IRONCLAUDE_PAID_RUN=1`. It is never repeated: no second rerun to chase a green result, and a failure is a finding.
- Tests to replace or port are named, never given by line number, because earlier tasks move the lines; re-grep before editing.
- The executor writes no issue comment, label or Project field. The U3 gate decision is written to `./artifacts/u3-gate-decision.md` and reported to the coordinator, who posts it.
- UNVERIFIED items stay marked as such until the step named in source section 8.3 settles them (V1 to V7, the wrapped C3 summary, the DD-7 window).
Start sha: 1d8d9fb9b7abef46e4ed25c92f3dcd68d1485e9d
Diff against the start snapshot: 
diff --git a/tests/paid/harness.py b/tests/paid/harness.py
index 539f540fd..bdd64cb26 100644
--- a/tests/paid/harness.py
+++ b/tests/paid/harness.py
@@ -30,6 +30,7 @@ import os
 import re
 import shlex
 import shutil
+import subprocess
 import threading
 import time
 import uuid
@@ -58,6 +59,20 @@ RELAY_EVERY_S = 300
 # clock skew between this process and the files' modification times
 NET_START_SKEW_S = 30
 CONTRACT = "WORKER-CONTRACT.md"
+DISPATCH_RE = re.compile(
+    r"ctx_[0-9a-f]{12}"
+)  # the Dispatch id shape of `worker-list` rows
+SWEEP_TIMEOUT_S = 300
+# the first-time gates of the paid rerun (issue 1142, U1-R11): one case-note line each, written by
+# `gate_note` from the case that owns the gate
+GATES = (
+    "c1_nudge",
+    "c1_answer",
+    "c2_pending",
+    "c4_one_row",
+    "c5_find_runs",
+    "c6_settlement",
+)
 EXPECTED_USD = {
     "C0": 0.5,
     "C1": 1.0,
@@ -181,6 +196,24 @@ def paid_test_title(run_id: str | None, name: str) -> str:
     return f"paid-test:{run_id or 'pending'}:{name}"
 
 
+def gate_note(notes: dict, gate: str, observed: str) -> None:
+    """One line per first-time gate in the case notes: what the gate saw."""
+    if gate not in GATES:
+        raise ValueError(f"unknown first-time gate {gate!r}")
+    notes.setdefault("first_time_gates", {})[gate] = observed
+
+
+def run_command(args: list[str]) -> tuple[int, str, str]:
+    """A plain subprocess (no shell): exit code, stdout, stderr. It never raises."""
+    try:
+        done = subprocess.run(
+            args, capture_output=True, text=True, timeout=SWEEP_TIMEOUT_S
+        )
+    except (OSError, subprocess.SubprocessError) as exc:
+        return -1, "", f"{type(exc).__name__}: {exc}"
+    return done.returncode, done.stdout, done.stderr
+
+
 _SUMMARY_START = re.compile(r'\{\s*"scan"')
 
 
@@ -601,6 +634,73 @@ class Suite:
         """The last summary of ``asks relay --send`` on the relay shell's text, or ``None``."""
         return parse_relay_summary(self.screen(self.relay_handle))
 
+    # --- rerun evidence (issue 1142, U1-R11): read-only, no model call, never raises ------------
+
+    def capture_titles(self, label: str) -> None:
+        """Save ``titles/<label>-worker-list.json`` and one ``worker-show`` file per Dispatch.
+
+        Both verbs are read-only and on the sweep allow list. A failed call is written into its
+        file as ``{"failed": <message>}`` and never raised, so a capture cannot halt the suite."""
+        folder = self.evidence / "titles"
+        folder.mkdir(parents=True, exist_ok=True)
+
+        def save(name: str, payload: object) -> None:
+            (folder / name).write_text(json.dumps(payload, indent=1), encoding="utf-8")
+
+        try:
+            listing = self.orca.call(
+                "orchestration", "worker-list", "--run", self.run_id
+            )
+        except HarnessError as exc:
+            save(f"{label}-worker-list.json", {"failed": str(exc)})
+            return
+        save(f"{label}-worker-list.json", listing)
+        rows = listing.get("workers") if isinstance(listing, dict) else None
+        for row in rows if isinstance(rows, list) else []:
+            dispatch = row.get("dispatchId") if isinstance(row, dict) else None
+            if not (isinstance(dispatch, str) and DISPATCH_RE.fullmatch(dispatch)):
+                continue
+            try:
+                shown = self.orca.call(
+                    "orchestration", "worker-show", "--dispatch", dispatch
+                )
+            except HarnessError as exc:
+                shown = {"failed": str(exc)}
+            save(f"{label}-worker-show-{dispatch}.json", shown)
+
+    def capture_sweep(
+        self,
+        kind: str,
+        runner: Callable[[list[str]], tuple[int, str, str]] = run_command,
+    ) -> dict:
+        """Save ``sweeps/<kind>/result.json``: ``default`` is what a person's plain sweep shows,
+        ``run`` names this suite's Run. The sweep writes its report files under
+        ``<repo>/.dev/sweeps/paid-run-<kind>`` (read-only on Orca, not zero-write). A non-zero
+        exit is recorded with its stderr, never raised."""
+        if kind not in ("default", "run"):
+            raise ValueError(f"unknown sweep capture {kind!r}")
+        output = self.repo / ".dev" / "sweeps" / f"paid-run-{kind}"
+        command = [
+            "uv", "run", "--project", str(self.repo), "superclaude", "sweep", "run",
+            "--root", str(self.repo), "--output", str(output),
+        ]  # fmt: skip
+        if kind == "run":
+            command += ["--run", self.run_id]
+        code, out, err = runner(command)
+        record = {
+            "command": command,
+            "exit_code": code,
+            "stdout": out,
+            "stderr": err,
+            "output_folder": str(output),
+        }
+        folder = self.evidence / "sweeps" / kind
+        folder.mkdir(parents=True, exist_ok=True)
+        (folder / "result.json").write_text(
+            json.dumps(record, indent=1), encoding="utf-8"
+        )
+        return record
+
     def check_budget(self, case: str | None = None) -> None:
         """Re-read every transcript, enforce the caps and the no-Opus rule, update the totals."""
         # an earlier attempt's spend counts against the same caps (set by the person who reruns)
diff --git a/tests/paid/test_harness.py b/tests/paid/test_harness.py
index 7a1cb8ad4..733a3209f 100644
--- a/tests/paid/test_harness.py
+++ b/tests/paid/test_harness.py
@@ -1321,3 +1321,214 @@ def test_relay_pass_summary_reads_the_relay_shell_text(tmp_path, monkeypatch):
     assert suite.relay_pass_summary() == SUMMARY and seen == ["term_relay"]
     monkeypatch.setattr(harness.Suite, "screen", lambda self, h: "nothing")
     assert suite.relay_pass_summary() is None
+
+
+# --- the rerun evidence helpers (issue 1142, Task 7) -------------------------------------------
+
+DISPATCH = "ctx_0123456789ab"
+RUN = "run_0123456789ab"
+
+
+def stub_orca(replies, calls):
+    """An `Orca` whose runner records its args and answers by verb: `(exit, text)` or a dict."""
+
+    def runner(args):
+        calls.append(args)
+        reply = replies.get(args[1], (0, json.dumps({"ok": True, "result": {}})))
+        return reply if isinstance(reply, tuple) else (0, json.dumps(reply))
+
+    return Orca(runner)
+
+
+def evidence_suite(tmp_path, orca=None):
+    fields = {"orca": orca} if orca is not None else {}
+    suite = harness.Suite(
+        repo=tmp_path / "repo", work=tmp_path, evidence=tmp_path / "ev", **fields
+    )
+    suite.run_id = RUN
+    suite.halted = ""  # as the module fixture sets it
+    return suite
+
+
+def test_the_title_capture_saves_the_list_and_one_show_file_per_dispatch(tmp_path):
+    calls = []
+    workers = [{"dispatchId": DISPATCH}, {"dispatchId": "../x"}, {"name": "no id"}]
+    orca = stub_orca(
+        {
+            "worker-list": {"ok": True, "result": {"workers": workers}},
+            "worker-show": {"ok": True, "result": {"terminal": {"title": "t"}}},
+        },
+        calls,
+    )
+    suite = evidence_suite(tmp_path, orca)
+    suite.capture_titles("at-ask")
+    suite.capture_titles("at-end")
+    folder = tmp_path / "ev" / "titles"
+    assert (
+        json.loads((folder / "at-ask-worker-list.json").read_text())["workers"]
+        == workers
+    )
+    shown = json.loads((folder / f"at-end-worker-show-{DISPATCH}.json").read_text())
+    assert shown == {"terminal": {"title": "t"}}
+    assert sorted(p.name for p in folder.iterdir()) == [
+        "at-ask-worker-list.json",
+        f"at-ask-worker-show-{DISPATCH}.json",
+        "at-end-worker-list.json",
+        f"at-end-worker-show-{DISPATCH}.json",
+    ]  # an id that is not a Dispatch id never becomes a file name
+    assert suite.halted == ""
+
+
+def test_the_title_capture_uses_only_read_only_verbs_on_the_sweep_allow_list(tmp_path):
+    from superclaude.cli.sweep import probes
+
+    calls = []
+    orca = stub_orca(
+        {
+            "worker-list": {
+                "ok": True,
+                "result": {"workers": [{"dispatchId": DISPATCH}]},
+            }
+        },
+        calls,
+    )
+    evidence_suite(tmp_path, orca).capture_titles("at-ask")
+    assert calls == [
+        ["orchestration", "worker-list", "--run", RUN, "--json"],
+        ["orchestration", "worker-show", "--dispatch", DISPATCH, "--json"],
+    ]
+    allowed = set(probes.ALLOWED_ORCA)
+    assert ("orchestration", "worker-list", "--run", "<run>", "--json") in allowed
+    assert (
+        "orchestration",
+        "worker-show",
+        "--dispatch",
+        "<dispatch>",
+        "--json",
+    ) in allowed
+
+
+def test_a_failed_title_capture_is_written_down_and_never_halts_the_suite(tmp_path):
+    failing = stub_orca(
+        {"worker-list": (1, json.dumps({"ok": False, "error": "boom"}))}, []
+    )
+    suite = evidence_suite(tmp_path, failing)
+    suite.capture_titles("at-ask")  # no raise
+    saved = json.loads(
+        (tmp_path / "ev" / "titles" / "at-ask-worker-list.json").read_text()
+    )
+    assert "boom" in saved["failed"] and suite.halted == ""
+    # a failing worker-show is written into its own file; the list is kept
+    half = stub_orca(
+        {
+            "worker-list": {
+                "ok": True,
+                "result": {"workers": [{"dispatchId": DISPATCH}]},
+            },
+            "worker-show": (1, json.dumps({"ok": False, "error": "gone"})),
+        },
+        [],
+    )
+    other = evidence_suite(tmp_path / "two", half)
+    other.capture_titles("at-end")
+    show = tmp_path / "two" / "ev" / "titles" / f"at-end-worker-show-{DISPATCH}.json"
+    assert "gone" in json.loads(show.read_text())["failed"] and other.halted == ""
+
+
+def test_the_sweep_captures_run_both_commands_under_dev_sweeps(tmp_path):
+    seen = []
+
+    def runner(args):
+        seen.append(args)
+        return 0, '{"report": "x"}', ""
+
+    suite = evidence_suite(tmp_path)
+    default = suite.capture_sweep("default", runner)
+    named = suite.capture_sweep("run", runner)
+    repo = str(tmp_path / "repo")
+    base = [
+        "uv",
+        "run",
+        "--project",
+        repo,
+        "superclaude",
+        "sweep",
+        "run",
+        "--root",
+        repo,
+    ]
+    assert seen[0] == [*base, "--output", f"{repo}/.dev/sweeps/paid-run-default"]
+    assert seen[1] == [
+        *base, "--output", f"{repo}/.dev/sweeps/paid-run-run", "--run", RUN,
+    ]  # fmt: skip
+    for record in (default, named):
+        assert record["output_folder"].startswith(f"{repo}/.dev/sweeps/")
+        assert record["exit_code"] == 0 and record["stdout"] == '{"report": "x"}'
+    saved = json.loads((tmp_path / "ev" / "sweeps" / "run" / "result.json").read_text())
+    assert saved["command"] == seen[1]
+    with pytest.raises(ValueError):
+        suite.capture_sweep("other", runner)
+
+
+def test_a_failed_sweep_capture_records_the_exit_code_and_stderr_and_never_raises(
+    tmp_path,
+):
+    suite = evidence_suite(tmp_path)
+    got = suite.capture_sweep("default", lambda args: (2, "", "no such Run"))
+    assert got["exit_code"] == 2 and got["stderr"] == "no such Run"
+    saved = json.loads(
+        (tmp_path / "ev" / "sweeps" / "default" / "result.json").read_text()
+    )
+    assert saved["exit_code"] == 2 and saved["stderr"] == "no such Run"
+    # the real runner turns a missing program into a recorded failure too
+    code, out, err = harness.run_command(["/nonexistent/program"])
+    assert code == -1 and out == "" and "FileNotFoundError" in err
+
+
+def test_each_first_time_gate_note_is_written_by_the_case_that_owns_it():
+    import ast
+
+    from tests.paid import test_terminal_asks_real as real
+
+    notes: dict = {}
+    harness.gate_note(notes, "c1_nudge", "left pending")
+    assert notes == {"first_time_gates": {"c1_nudge": "left pending"}}
+    with pytest.raises(ValueError):
+        harness.gate_note(notes, "c9_other", "x")
+    owner = {
+        "c1_nudge": "test_c1_marker_ask_without_dispatch",
+        "c1_answer": "test_c1_marker_ask_without_dispatch",
+        "c2_pending": "test_c2_selection_ask",
+        "c4_one_row": "test_c4_dispatch_worker_ask",
+        "c5_find_runs": "test_c5_real_automation_with_coordinator_busy",
+        "c6_settlement": "test_c6_two_asks_crash_and_concurrency",
+    }
+    assert set(harness.GATES) == set(owner)
+    tree = ast.parse(Path(real.__file__).read_text(encoding="utf-8"))
+    written: list[tuple[str, str]] = []
+    for func in ast.walk(tree):
+        if not isinstance(func, ast.FunctionDef):
+            continue
+        for call in ast.walk(func):
+            if (
+                isinstance(call, ast.Call)
+                and getattr(call.func, "id", None) == "gate_note"
+                and isinstance(call.args[1], ast.Constant)
+            ):
+                written.append((call.args[1].value, func.name))
+    assert sorted(written) == sorted(owner.items())  # each gate once, in its own case
+
+
+def test_case_c4_takes_the_rerun_captures_at_the_ask_and_at_the_end():
+    from tests.paid import test_terminal_asks_real as real
+
+    source = inspect.getsource(real.test_c4_dispatch_worker_ask)
+    for call in (
+        'suite.capture_titles("at-ask")',
+        'suite.capture_sweep("default")',
+        'suite.capture_sweep("run")',
+        'suite.capture_titles("at-end")',
+    ):
+        assert source.count(call) == 1, call
+    assert source.index('"at-ask"') < source.index("delivered_within_limit")
+    assert source.index("delivered_within_limit") < source.index('"at-end"')
diff --git a/tests/paid/test_terminal_asks_real.py b/tests/paid/test_terminal_asks_real.py
index 59977e12c..8e2486f1d 100644
--- a/tests/paid/test_terminal_asks_real.py
+++ b/tests/paid/test_terminal_asks_real.py
@@ -33,6 +33,7 @@ from .harness import (
     HarnessError,
     Suite,
     find_key,
+    gate_note,
 )
 
 pytestmark = pytest.mark.paid_real
@@ -219,6 +220,7 @@ def test_c1_marker_ask_without_dispatch(suite):
         assert ledger(suite)[ask_id]["resolution"] == "pending", (
             "closed by an injected nudge"
         )
+        gate_note(notes, "c1_nudge", "a bare `continue` left the ask pending")
         suite.orca.call(
             "terminal",
             "send",
@@ -233,6 +235,7 @@ def test_c1_marker_ask_without_dispatch(suite):
         assert ledger(suite)[ask_id]["resolution"] == "reply_observed", (
             "not closed by a real answer"
         )
+        gate_note(notes, "c1_answer", "a real answer closed the ask: reply_observed")
         source_texts = timing.user_texts(worker.transcript)
         assert not any("[ASK-RELAY]" in t for t in source_texts), (
             "the source session was messaged"
@@ -259,6 +262,7 @@ def test_c2_selection_ask(suite):
         assert rows[0]["ask_id"] == ask_id, "an extra row from a copied record"
         suite.relay_pass()  # still pending after another scan: nothing answered it
         assert ledger(suite)[ask_id]["resolution"] == "pending"
+        gate_note(notes, "c2_pending", "still pending after a second relay pass")
         notes["fixture_94_minutes"] = (
             "not exercised live: tests/sweep/test_asks.py::"
             "test_a_selection_stays_pending_94_minutes_with_no_tool_result holds the fixture"
@@ -337,6 +341,11 @@ def test_c4_dispatch_worker_ask(suite):
         )
         assert found, "the Dispatch worker made no `orchestration ask` Bash call"
         when, tool_use_id = found
+        # rerun evidence while the worker waits (issue 1142): the worker titles and what a plain
+        # sweep and a Run-bound sweep show; none of it can fail the case
+        suite.capture_titles("at-ask")
+        suite.capture_sweep("default")
+        suite.capture_sweep("run")
         ask_id = timing.selection_ask_id(sid, tool_use_id)  # the `tu:` form
         # the push: the coordinator's own `[PUSH-SEEN]` line for the worker's question; the table
         # says about 5 to 6 minutes, so the upper bound of 6 minutes is asserted (a faster push
@@ -350,6 +359,7 @@ def test_c4_dispatch_worker_ask(suite):
         delivered_within_limit(suite, when, ask_id, notes)
         rows = rows_of(suite, sid)
         assert len(rows) == 1, "not exactly one ledger row"
+        gate_note(notes, "c4_one_row", "exactly one ledger row for the Dispatch ask")
         assert rows[0]["ask_id"] == ask_id, (
             "the row is not joined to the Bash ask (`tu:`)"
         )
@@ -357,6 +367,7 @@ def test_c4_dispatch_worker_ask(suite):
         time.sleep(
             90
         )  # long enough for the coordinator to print a duplicate, if one was sent
+        suite.capture_titles("at-end")
         assert (
             timing.relay_count(suite.coordinator_transcript(), rows[0]["ask_id"]) == 1
         )
@@ -439,6 +450,7 @@ def test_c5_real_automation_with_coordinator_busy(suite):
                 runs = suite.orca.call("automations", "runs", suite.net_id)
                 notes["automation_runs"] = runs
                 assert find_runs(runs), "Orca shows no run of the automation"
+                gate_note(notes, "c5_find_runs", "Orca lists a run of the automation")
             finally:
                 # C5-only, and it never hides the failure above: a C5 that failed with no printed
                 # relay line still records the sleep window, delivered_at and mailbox arrival
@@ -490,6 +502,11 @@ def test_c6_two_asks_crash_and_concurrency(suite):
         assert ledger(suite)[s_id]["resolution"] == "pending", (
             "the answer settled the other ask"
         )
+        gate_note(
+            notes,
+            "c6_settlement",
+            "the marker row settled, the selection stayed pending",
+        )
         # crash fixture: a pass dies between "relaying" and "delivered"
         crash = suite.work / "crash.json"
         now = datetime.now(timezone.utc)


Codegraph context
index_state: fresh
checked_at: 2026-12-05T00:27:24Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): New names only: Suite.capture_titles, Suite.capture_sweep, run_command, gate_note, GATES, DISPATCH_RE, SWEEP_TIMEOUT_S in tests/paid/harness.py; the paid cases in tests/paid/test_terminal_asks_real.py call them (C1, C2, C4, C5, C6); no existing symbol changed signature. Plan wording to reconcile: a first-time-gate note is one entry in notes['first_time_gates'][<gate>] written by gate_note from the owning case; the free test pins each gate to its owning case function by AST. The sweep capture runs 'uv run ... superclaude sweep run' as a plain subprocess; the paid cases are skipped here, so that real call is not exercised by any free test (a runner fixture stands in).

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
