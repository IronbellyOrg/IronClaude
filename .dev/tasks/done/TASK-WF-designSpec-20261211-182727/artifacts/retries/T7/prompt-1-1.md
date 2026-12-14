adfb46cd0a2f22306f03662c817c9694f671bee2
Review one task for spec compliance.

Task brief: ## Task 7: Make _launch save a watcher-made id before the call and send it, and update every test that pins the old argv or the id-less entries

Depends on: Task 2, Task 4, Task 5, Task 6

In `_launch` in `src/superclaude/cli/issue_watch/cycle.py` (line 1864): after the dry-run return (line 1867) and after revalidation, take one reading `now = self.now()`, call `d.new_operation_id(now)`, and put the id in `PendingContext` (constructed at line 1892). Move the existing block `mark_pending`, `set_seen_status`, `_save()` (lines 1901 to 1915) into one private helper `_write_pending(c, item, ctx, now, before_pending)` that the fallback of Task 8 can run again, with the order unchanged: pending write, save, cut-off check with its undo (lines 1918 to 1922, which restores the whole earlier document, so the id is dropped and the next cycle makes a fresh one), `_remember_prompt`, launch call. Call `d.launcher.launch(orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S, operation_id=op_id)`; the timeout stays 120.0 and is never shortened. The three outcome branches (lines 1926 to 1941) stay: `launched` calls `mark_launched` with the reply id, `unknown` calls `mark_unknown` with the outcome id (which now keeps the saved id, Task 2), `spawn_error` calls `mark_spawn_error` (which now clears the id). `sweep` (`record.py:801`) is unchanged: an orphaned `pending` entry keeps its id and is not replayed. Then update the tests that encode the old 12-element argv or an id-less entry. The cycle's first launch is allowed exactly one new flag pair, `--retry-launch <id>` before `--json`. Tests to change, found by running the suite: `test_the_launch_the_cycle_makes_is_the_literal_argv_in_the_worktree` (`tests/issue_watch/test_security_invariants.py:1070-1094`, including the `len(...) == 12` assertion and the T10 header comment at `:1033`, while `test_launch_argv_is_the_twelve_element_list_with_no_extra_flag` at `:1045-1067` stays), the `run_world` helper and its `launches` and `argvs` records (`:399` and following), `_orca_reply` in `tests/issue_watch/test_no_text.py:489-496` (it keys a scripted reply by `launch_argv`), the launch tests in `tests/issue_watch/test_cli_e2e.py` (`:337-367` and `:412`, which assert a literal 12-element argv), `test_build_deps_wires_the_real_dependencies_from_the_config` (`tests/issue_watch/test_cli.py:973`), the pending-entry and unknown-entry assertions in `tests/issue_watch/test_cycle.py` (the peeked `pending` entry near lines 4100 to 4131, `_UNKNOWN_OUTCOMES` and the test at `:4200-4231`) and `assert_pending` and `_assert_swept_by_first_rerun` in `tests/issue_watch/test_crash_injection.py` (`:170-182` and `:204-214`). Each updated test asserts the id element matches `ORCA_ID_PATTERN` and equals the id stored in the `pending` entry, or the injected id, never a hard-coded random value. The suite is red between the first edit of `_launch` and the last of these test edits, and green when the task ends.

Acceptance criteria:
T7.AC1: A fake launcher whose `on_call` reads `dispatch.json` finds, in the `pending` entry at call time, the exact id passed as `operation_id`, plus the stored prompt and approval fields (save before call).
T7.AC2: An injected `_save()` failure (an `OSError` from the store) ends the cycle with `state_dir_unwritable` and the launcher is called zero times; a deadline that has passed after the pending save leaves no entry, no id and zero launcher calls, and the next cycle's id differs from the dropped one.
T7.AC3: After a timeout, a non-JSON reply, a missing reply id, a non-zero exit, a matching id and a mismatched id, the entry holds the saved id (a matched `launched` outcome holds the reply id, which equals it), and a store reload gives an equal entry; the audit reason stays `launch_unknown` for every `unknown` branch and no new audit reason exists.
T7.AC4: A `spawn_error` outcome leaves `abandoned` with no id and the entry is not replayable (`retry_due` returns `not_unknown`); a dry run calls the id maker zero times, writes no entry and calls no launcher; a fake-runner timeout that never reaches the host ends `unknown` with the saved id.
T7.AC5: The cycle-level argv test asserts the literal 14-element list with `--retry-launch` and an id matching `^\d{13}-[0-9a-f]{32}$` before `--json`; `test_launch_argv_is_the_twelve_element_list_with_no_extra_flag` is untouched and green.
T7.AC6: `uv run pytest tests/issue_watch -q` and `make lint` pass, `tests/issue_watch/test_auto_retry_gate.py` is unedited, and `launch.AUTO_RETRY_ALLOWED` is still False.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: adfb46cd0a2f22306f03662c817c9694f671bee2
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index b92ae5fd6..1befe1759 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -1890,6 +1890,8 @@ class _Cycle:
         self._origin_gate()
         assert self.doc is not None and self.login is not None
         assert self.account_id is not None
+        now = self.now()  # one reading: the id time and the pending time agree
+        op_id = d.new_operation_id(now)  # watcher-made, saved before the call
         ctx = record.PendingContext(
             approver_id=approval.approver_id,  # type: ignore[arg-type]
             approval_event_id=approval.approval_event_id,  # type: ignore[arg-type]
@@ -1898,9 +1900,47 @@ class _Cycle:
             launch_login=self.login,
             launch_account_id=self.account_id,
             launch_prompt=prompt,
+            operation_id=op_id,
         )
         before_pending = self.doc  # restored whole: a partial undo fails validate
-        self._set(record.mark_pending(self.doc, c.n, ctx, self.now()))
+        self._write_pending(c, item, ctx, now, before_pending)
+        _remember_prompt(cfg.state_dir, c.n, prompt)
+        outcome = d.launcher.launch(
+            orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S, operation_id=op_id
+        )
+        now = self.now()  # a fresh reading taken after the launcher returned
+        if outcome.kind == "launched":
+            op = outcome.operation_id or ""
+            self._set(record.mark_launched(self.doc, c.n, op, now))
+            self.launched_issue = c.n
+            return "launched", "launched"
+        if item.status_name == "Implement":
+            # No child is known to run: keep the source Status for a reset retry.
+            self._set(record.restore_seen_status(self.doc, c.n, c.seen_prior))
+        if outcome.kind == "unknown":
+            self._set(record.mark_unknown(self.doc, c.n, outcome.operation_id, now))
+            self.attempted_issue = c.n
+            self._cond("launch_unknown")
+            return "launch_unknown", "unknown"
+        self._set(record.mark_spawn_error(self.doc, c.n, now))
+        self._cond("spawn_error")
+        return "spawn_error", "abandoned"
+
+    def _write_pending(
+        self,
+        c: _Cand,
+        item: predicates.ProjectItem,
+        ctx: record.PendingContext,
+        now: datetime,
+        before_pending: StoreDoc,
+    ) -> None:
+        """Write the ``pending`` entry durably, or put ``before_pending`` back.
+
+        The pending write, the seen-status write and the save, then the cut-off
+        check with its undo. A step the legacy relaunch can run again.
+        """
+        assert self.doc is not None
+        self._set(record.mark_pending(self.doc, c.n, ctx, now))
         c.marked = True
         # Issue 891: Implement (like every Status) is recorded only now, so a
         # skipped or failed attempt leaves the earlier value for the retry.
@@ -1909,37 +1949,19 @@ class _Cycle:
                 self.doc,
                 c.n,
                 item.status_name or "",
-                self.now(),
+                now,
                 [i.number for i in self.discovered or ()],
             )
         )
         self._save()  # FR-010: durable before the launch call
         # Reflect R-1: the pending save may itself have crossed the 120 s cut-off
-        # (design 647, AC-19). Put the previous document back and start no launch.
+        # (design 647, AC-19). Put the previous document back and start no launch;
+        # the id goes with it, and the next cycle makes a fresh one.
         if not self.deadline.launch_allowed():
             self._set(before_pending)
             c.marked = False
             self._save()
             raise _Skip("budget_exhausted")
-        _remember_prompt(cfg.state_dir, c.n, prompt)
-        outcome = d.launcher.launch(orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S)
-        now = self.now()
-        if outcome.kind == "launched":
-            op = outcome.operation_id or ""
-            self._set(record.mark_launched(self.doc, c.n, op, now))
-            self.launched_issue = c.n
-            return "launched", "launched"
-        if item.status_name == "Implement":
-            # No child is known to run: keep the source Status for a reset retry.
-            self._set(record.restore_seen_status(self.doc, c.n, c.seen_prior))
-        if outcome.kind == "unknown":
-            self._set(record.mark_unknown(self.doc, c.n, outcome.operation_id, now))
-            self.attempted_issue = c.n
-            self._cond("launch_unknown")
-            return "launch_unknown", "unknown"
-        self._set(record.mark_spawn_error(self.doc, c.n, now))
-        self._cond("spawn_error")
-        return "spawn_error", "abandoned"
 
     # -- W11: the recovery pass (source sections 4.2 to 4.4) -----------------------
 
diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index 3b1ce552f..43cd0f01f 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -1234,6 +1234,8 @@ def gh_world(tmp_path):
 
 STUB_TOOLS = ("gh", "orca", "orca-ide", "git")
 STUB_UNSCRIPTED_STDERR = "stub: unscripted argv"
+STUB_ECHO_ID = "@@retry-launch-id@@"
+"""In a rule's ``stdout``, replaced by the stub with the id after ``--retry-launch``."""
 
 # One template for all four stubs. Standard library only; the shebang names
 # /usr/bin/env by absolute path and finds python3 in linkbin.
@@ -1299,7 +1301,14 @@ def main():
         sys.exit(99)
     if rule.get("sleep"):
         time.sleep(float(rule["sleep"]))
-    sys.stdout.buffer.write(rule.get("stdout", "").encode("utf-8"))
+    stdout = rule.get("stdout", "")
+    if "--retry-launch" in argv:
+        # Echo: the reply carries the id this very call was sent, as a host that
+        # accepts the id does (the cycle makes a random id, so no rule can name it).
+        stdout = stdout.replace(
+            "__ECHO__", argv[argv.index("--retry-launch") + 1]
+        )
+    sys.stdout.buffer.write(stdout.encode("utf-8"))
     sys.stdout.buffer.flush()
     sys.stderr.buffer.write(rule.get("stderr", "").encode("utf-8"))
     sys.stderr.buffer.flush()
@@ -1316,7 +1325,9 @@ def write_scenario(tmp_path: Path, rules: dict[str, list[dict]]) -> Path:
     ``rules`` maps a stub name to its rules, each ``{"argv_prefix": [...],
     "exit": int, "stdout": str, "stderr": str, "sleep": float}`` with only
     ``argv_prefix`` required. The first rule whose prefix starts the arguments
-    wins. Returns the path. Calling it again replaces the scenario.
+    wins. Returns the path. Calling it again replaces the scenario. A ``stdout``
+    holding ``STUB_ECHO_ID`` gets the id after ``--retry-launch`` of the same
+    call put in its place, so a scripted launch reply can echo the id it was sent.
     """
     for tool, tool_rules in rules.items():
         if tool not in STUB_TOOLS:
@@ -1394,9 +1405,9 @@ def stub_path(tmp_path):
     for name in STUB_TOOLS:
         stub = stubbin / name
         stub.write_text(
-            _STUB_TEMPLATE.replace("__TOOL__", name).replace(
-                "__UNSCRIPTED__", STUB_UNSCRIPTED_STDERR
-            ),
+            _STUB_TEMPLATE.replace("__TOOL__", name)
+            .replace("__UNSCRIPTED__", STUB_UNSCRIPTED_STDERR)
+            .replace("__ECHO__", STUB_ECHO_ID),
             encoding="utf-8",
         )
         stub.chmod(0o755)
diff --git a/tests/issue_watch/test_cli.py b/tests/issue_watch/test_cli.py
index b775fbe41..893d64895 100644
--- a/tests/issue_watch/test_cli.py
+++ b/tests/issue_watch/test_cli.py
@@ -34,6 +34,7 @@ from click.testing import CliRunner
 from superclaude.cli.issue_watch import audit, cli, cycle, github, launch, record
 from superclaude.cli.issue_watch import runner as runner_mod
 from superclaude.cli.issue_watch.cli import issue_watch_group
+from superclaude.cli.issue_watch.predicates import ORCA_ID_PATTERN
 from superclaude.cli.issue_watch.record import Entry
 from superclaude.cli.main import main
 
@@ -1010,6 +1011,32 @@ def test_build_deps_wires_the_real_dependencies_from_the_config(config, monkeypa
             str(config.worktree),
         )
     ]
+    # The real id maker is wired, and the real launcher sends the id it is given
+    # as ``--retry-launch <id>`` (14 elements) in the same worktree.
+    assert deps.new_operation_id is launch.new_operation_id
+    op_id = deps.new_operation_id(deps.clock.now())
+    assert ORCA_ID_PATTERN.fullmatch(op_id)
+    seen.clear()
+    deps.launcher.launch(
+        "orca-x",
+        config.worktree,
+        "/sc:issue --claim 9 --pipeline none --stage research",
+        30.0,
+        operation_id=op_id,
+    )
+    assert seen == [
+        (
+            launch.retry_argv(
+                "orca-x",
+                config.worktree,
+                "/sc:issue --claim 9 --pipeline none --stage research",
+                op_id,
+            ),
+            30.0,
+            str(config.worktree),
+        )
+    ]
+    assert len(seen[0][0]) == 14
 
 
 # -- once: an unexpected exception (Gate C fix C-3, C-7) ---------------------------
diff --git a/tests/issue_watch/test_cli_e2e.py b/tests/issue_watch/test_cli_e2e.py
index b53f749fe..08801ce0a 100644
--- a/tests/issue_watch/test_cli_e2e.py
+++ b/tests/issue_watch/test_cli_e2e.py
@@ -22,12 +22,13 @@ from datetime import datetime, timedelta, timezone
 from pathlib import Path
 
 from superclaude.cli.issue_watch import cycle, github
-from superclaude.cli.issue_watch.predicates import parse_utc
+from superclaude.cli.issue_watch.predicates import ORCA_ID_PATTERN, parse_utc
 
 from .conftest import (
     APPROVER_ID,
     OWN_LOGIN,
     PROJECT_ID,
+    STUB_ECHO_ID,
     STUB_TOOLS,
     FakeClock,
     GhWorld,
@@ -176,8 +177,15 @@ class Watcher:
             }
         )
         if launch_reply is not None:
+            # The cycle makes a random id and sends it; the stub echoes it back, as
+            # a host that takes the id does. The captured reply keeps its fixed id
+            # in the fixture file; only this copy changes.
+            echoed = {
+                **launch_reply,
+                "result": {**launch_reply["result"], "operationId": STUB_ECHO_ID},
+            }
             rules["orca-ide"].append(
-                {"argv_prefix": ["agent", "launch"], "stdout": json.dumps(launch_reply)}
+                {"argv_prefix": ["agent", "launch"], "stdout": json.dumps(echoed)}
             )
         return write_scenario(self.tmp_path, rules)
 
@@ -239,8 +247,13 @@ def eligible_issue(world: GhWorld, created: datetime) -> None:
     )
 
 
-def launch_argv_literal(orca: str, worktree: Path) -> list[str]:
-    """The FR-013 argv, written out element by element (12 elements)."""
+def launch_argv_literal(orca: str, worktree: Path, op_id: str) -> list[str]:
+    """The FR-013 argv, written out element by element (14 elements).
+
+    The cycle's first launch is the 12-element list plus exactly
+    ``--retry-launch <id>`` before ``--json`` (issue 1062); the id is random, so the
+    caller passes the one the stub saw.
+    """
     return [
         orca,
         "agent",
@@ -253,11 +266,26 @@ def launch_argv_literal(orca: str, worktree: Path) -> list[str]:
         "terminal",
         "--prompt",
         "/sc:issue --claim 9 --pipeline none --stage research",
+        "--retry-launch",
+        op_id,
         "--json",
     ]
 
 
-def expected_eligible_sequence(watcher: Watcher) -> list[tuple[str, list[str]]]:
+def sent_id(calls: list[dict]) -> str:
+    """The id after ``--retry-launch`` in the one launch call; it matches the pattern."""
+    launches = [c for c in calls if c["argv"][:2] == ["agent", "launch"]]
+    assert len(launches) == 1, launches
+    argv = launches[0]["argv"]
+    assert argv.count("--retry-launch") == 1, argv
+    op_id = argv[argv.index("--retry-launch") + 1]
+    assert ORCA_ID_PATTERN.fullmatch(op_id), op_id
+    return op_id
+
+
+def expected_eligible_sequence(
+    watcher: Watcher, op_id: str
+) -> list[tuple[str, list[str]]]:
     """Every external call of the one-eligible-issue cycle, in order (FR-001)."""
     wt = str(watcher.config.worktree)
     git = ["-C", wt, "remote", "get-url", "origin"]
@@ -276,7 +304,7 @@ def expected_eligible_sequence(watcher: Watcher) -> list[tuple[str, list[str]]]:
         ("gh", github.argv_approval_events(ISSUE)[1:]),
         ("gh", github.argv_project_items(ISSUE)[1:]),
         ("git", git),
-        ("orca-ide", launch_argv_literal("ORCA", watcher.config.worktree)[1:]),
+        ("orca-ide", launch_argv_literal("ORCA", watcher.config.worktree, op_id)[1:]),
     ]
 
 
@@ -334,7 +362,7 @@ def test_fr001_idle_cycle_makes_exactly_two_gh_calls(tmp_path, stub_path):
 
 
 def test_fr010_fr013_eligible_issue_launches_once_through_orca_ide(tmp_path, stub_path):
-    """FR-010, FR-013, FR-003, AC-1: one launch, 12-element argv, pending at launch."""
+    """FR-010, FR-013, FR-003, AC-1: one launch, 14-element argv, pending at launch."""
     assert_local_filesystem(tmp_path)
     watcher = make_watcher(tmp_path, stub_path)
     created = watcher.init_state()
@@ -352,19 +380,21 @@ def test_fr010_fr013_eligible_issue_launches_once_through_orca_ide(tmp_path, stu
     assert done.stdout == "cycle: cycle_complete\nexit: 0\nlaunched: 9\n", done.stdout
     assert done.stderr == ""
     calls = watcher.calls()
+    op_id = sent_id(calls)
     # every external call, in order; the stub never sees the program path
-    assert [argv_of(c) for c in calls] == expected_eligible_sequence(watcher), [
+    assert [argv_of(c) for c in calls] == expected_eligible_sequence(watcher, op_id), [
         argv_of(c) for c in calls
     ]
-    # FR-013: the 12-element argv, with the program path, equals the literal list
+    # FR-013: the 14-element argv (12 plus ``--retry-launch <id>``), with the
+    # program path, equals the literal list
     launches = [c for c in calls if c["argv"][:2] == ["agent", "launch"]]
     assert len(launches) == 1, launches
     launch_call = launches[0]
     assert launch_call["tool"] == "orca-ide"
     assert [orca_ide, *launch_call["argv"]] == launch_argv_literal(
-        orca_ide, watcher.config.worktree
+        orca_ide, watcher.config.worktree, op_id
     )
-    assert len([orca_ide, *launch_call["argv"]]) == 12
+    assert len([orca_ide, *launch_call["argv"]]) == 14
     assert launch_call["argv"][launch_call["argv"].index("--prompt") + 1] == (
         "/sc:issue --claim 9 --pipeline none --stage research"
     )
@@ -384,13 +414,15 @@ def test_fr010_fr013_eligible_issue_launches_once_through_orca_ide(tmp_path, stu
     assert at_launch["launches"] == 1, at_launch
     assert at_launch["consumed_at"] is not None, at_launch
     assert at_launch["launch_cwd"] == str(watcher.config.worktree), at_launch
+    # the watcher-made id was already saved, and is the id the call carried
+    assert at_launch["operation_id"] == op_id, at_launch
     # no other stub call took a snapshot
     assert [c["call"] for c in calls if "dispatch_json" in c] == [launch_call["call"]]
     # the final store shows the launch
     final = watcher.store()["entries"][str(ISSUE)]
     assert final["state"] == "launched", final
     assert final["launches"] == 1, final
-    assert final["operation_id"] == "op-test-0001", final
+    assert final["operation_id"] == op_id, final
     # the audit trail: one launched decision, then the cycle line
     lines = watcher.audit_lines()
     decisions = [x for x in lines if x["kind"] == "decision"]
diff --git a/tests/issue_watch/test_crash_injection.py b/tests/issue_watch/test_crash_injection.py
index d9ad15e77..482ce22a1 100644
--- a/tests/issue_watch/test_crash_injection.py
+++ b/tests/issue_watch/test_crash_injection.py
@@ -21,6 +21,7 @@ import pytest
 
 from superclaude.cli.issue_watch import cycle, github, record
 from superclaude.cli.issue_watch.launch import RetryOutcome
+from superclaude.cli.issue_watch.predicates import ORCA_ID_PATTERN
 from superclaude.cli.issue_watch.record import Entry, FileStore
 
 from .conftest import (
@@ -173,7 +174,11 @@ class Rig:
         assert entry is not None
         assert (entry.state, entry.launches, entry.attempts) == ("pending", 1, 0)
         assert (entry.consumed_at, entry.pending_at) == (when, when)
-        assert (entry.operation_id, entry.last_reason) == (None, None)
+        # The watcher-made id is saved with the pending entry, before any launch.
+        # The first cycle's injected maker gives ``orca_id_at(when, 1)``.
+        assert ORCA_ID_PATTERN.fullmatch(entry.operation_id or "")
+        assert entry.operation_id == orca_id_at(when, 1)
+        assert entry.last_reason is None
         assert (entry.approver_id, entry.approval_event_id) == (
             APPROVER_ID,
             int(T_APPROVED.timestamp()),  # a field event's id is its epoch second
@@ -209,7 +214,9 @@ def _assert_swept_by_first_rerun(rig: Rig, runs: list[Run], when_pending) -> Non
     entry = runs[0].entry
     assert (entry.state, entry.last_reason) == ("abandoned", "pending_orphan")
     assert entry.launches == 1
-    assert entry.operation_id is None
+    # The sweep keeps the saved id and never replays it (the gate is closed).
+    assert entry.operation_id == orca_id_at(when_pending, 1)
+    assert rig.rerun_launcher.retry_calls == []
     assert (entry.consumed_at, entry.pending_at) == (when_pending, when_pending)
     assert entry.updated_at == runs[0].when
     assert rig.launched_decisions() == []
@@ -324,6 +331,8 @@ def test_c4_crash_after_the_spawn_is_swept_and_never_launched_again__nfr005(
     doc = rig.doc()
     assert (doc.considered, doc.last_completed_cycle_at) == ({}, None)
     assert [call[2] for call in rig.crash_launcher.calls] == [PROMPT]
+    # the id that was sent is the id that was saved before the call
+    assert rig.crash_launcher.operation_ids == [rig.entry().operation_id]
     rig.assert_untouched_audit()
     rig.check_at_most_once("after the crash")
     _assert_swept_by_first_rerun(rig, rig.reruns(), CYCLE_NOW)
@@ -339,6 +348,7 @@ def test_an_exception_out_of_the_launcher_leaves_the_same_state_as_c4__nfr005(
     assert str(error) == "fake: launcher failed"
     rig.assert_pending(rig.entry(), CYCLE_NOW)
     assert [call[2] for call in boom.calls] == [PROMPT]
+    assert boom.operation_ids == [rig.entry().operation_id]  # sent id == saved id
     rig.assert_untouched_audit()
     rig.check_at_most_once("after the exception")
     _assert_swept_by_first_rerun(rig, rig.reruns(), CYCLE_NOW)
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index bbecea460..2a1ed1279 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -4108,13 +4108,17 @@ def test_the_launch_steps_run_in_the_fr014_order_and_pending_is_durable__fr010_f
     # Every read and probe call is done when the launch call starts.
     ((entries, calls_at_launch),) = seen
     assert calls_at_launch == len(_LAUNCH_TRACE) + _approval_calls(world)
+    # The watcher-made id is in the entry at call time and is the id sent.
+    (sent,) = launcher.operation_ids
+    assert ORCA_ID_PATTERN.fullmatch(sent or "")
+    assert sent == orca_id_at(CYCLE_NOW, 1)  # the injected maker, first call
     assert entries == {
         "9": {
             "issue": 9,
             "state": "pending",
             "attempts": 0,
             "launches": 1,
-            "operation_id": None,
+            "operation_id": sent,
             "approver_id": APPROVER_ID,
             "approval_event_id": _APPROVAL_ID,
             "approved_at": "2026-11-07T12:02:00Z",
@@ -4132,6 +4136,8 @@ def test_the_launch_steps_run_in_the_fr014_order_and_pending_is_durable__fr010_f
         }
     }
     assert launcher.calls == [(ORCA_PATH, str(world.config.worktree), _CLAIM_9, 120.0)]
+    assert len(launcher.argvs[0]) == 14  # the id travels as ``--retry-launch <id>``
+    assert launcher.argvs[0][-3:] == ["--retry-launch", sent, "--json"]
     # After the launch the stored prompt is the one the launcher received.
     assert _entry(tmp_state, 9).launch_prompt == launcher.calls[0][2]
     probe_at = next(i for i, (a, _) in enumerate(world.runner.calls) if "skills" in a)
@@ -4222,7 +4228,13 @@ def test_an_unknown_launch_outcome_is_exit_7_and_consumes_the_slot__fr014(
     assert [(p["state"], p["launches"]) for p in pending_seen] == [("pending", 1)]
     entry = _entry(tmp_state, 9)
     assert (entry.state, entry.launches, entry.attempts) == ("unknown", 1, 0)
-    assert entry.operation_id == operation_id
+    # The entry holds the id saved before the call, whatever the outcome supplied
+    # (``operation_id`` is what the outcome carried, None or a different id).
+    (sent,) = launcher.operation_ids
+    assert ORCA_ID_PATTERN.fullmatch(sent or "")
+    assert pending_seen[0]["operation_id"] == sent
+    assert entry.operation_id == sent
+    assert operation_id != sent
     assert entry.last_reason == "launch_unknown"
     assert (entry.consumed_at, entry.pending_at) == (CYCLE_NOW, CYCLE_NOW)
     lines = _lines_of(tmp_state, res)
@@ -4238,7 +4250,13 @@ def test_a_spawn_error_is_abandoned_spawn_error_and_exit_7__fr014(
 ):
     world = gh_world()
     world.issue(9)
-    launcher = FakeLauncher([spawn_error_outcome()])
+    held: list[str | None] = []
+
+    def peek():
+        raw = json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))
+        held.append(raw["entries"]["9"]["operation_id"])
+
+    launcher = FakeLauncher([spawn_error_outcome()], on_call=peek)
     res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
     assert (res.exit_code, res.reason, res.launched_issue) == (7, "spawn_error", None)
     entry = _entry(tmp_state, 9)
@@ -4247,7 +4265,11 @@ def test_a_spawn_error_is_abandoned_spawn_error_and_exit_7__fr014(
         1,
         "spawn_error",
     )
+    # The id was saved before the call; nothing was sent, so the outcome clears it,
+    # and an abandoned entry is never replayable.
+    assert launcher.operation_ids == held and ORCA_ID_PATTERN.fullmatch(held[0] or "")
     assert entry.operation_id is None
+    assert record.retry_due(entry, CYCLE_NOW) == "not_unknown"
     assert entry.pending_at == CYCLE_NOW
     lines = _lines_of(tmp_state, res)
     (decision,) = _of_kind(lines, "decision")
@@ -4255,6 +4277,170 @@ def test_a_spawn_error_is_abandoned_spawn_error_and_exit_7__fr014(
     assert _the_cycle_line(lines)["exit"] == 7
 
 
+# ==============================================================================
+# Issue 1062: the watcher makes the operation id, saves it with the pending entry
+# before the call, and sends it as ``--retry-launch <id>``
+# ==============================================================================
+
+# The first id the injected maker of ``make_deps`` returns for a cycle at CYCLE_NOW.
+_SAVED_ID = orca_id_at(CYCLE_NOW, 1)
+_OTHER_ID = orca_id_at(CYCLE_NOW, 2)
+
+
+def test_the_pending_entry_holds_the_id_prompt_and_approval_when_the_call_starts__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    seen: list[dict] = []
+
+    def peek():
+        raw = json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))
+        seen.append(raw["entries"]["9"])
+
+    launcher = FakeLauncher([launched_outcome()], on_call=peek)
+    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    assert res.launched_issue == 9
+    (at_call,) = seen
+    (sent,) = launcher.operation_ids
+    assert sent == _SAVED_ID and ORCA_ID_PATTERN.fullmatch(sent)
+    assert at_call["state"] == "pending"
+    assert at_call["operation_id"] == sent  # saved before the call, the id passed
+    assert at_call["launch_prompt"] == _CLAIM_9 == launcher.calls[0][2]
+    assert (
+        at_call["approver_id"],
+        at_call["approval_event_id"],
+        at_call["approved_at"],
+    ) == (APPROVER_ID, _APPROVAL_ID, "2026-11-07T12:02:00Z")
+
+
+def test_a_failed_pending_save_makes_one_id_and_never_calls_the_launcher__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    store = FailingStore(tmp_state, fail_saves=(1,), error=OSError("fake: disk full"))
+    deps = world.deps(tmp_path, tmp_state)
+    made: list[str] = []
+    maker = deps.new_operation_id
+    deps = replace(
+        deps,
+        store=store,
+        new_operation_id=lambda when: made.append(maker(when)) or made[-1],
+    )
+    res = cycle.run_cycle(deps, False)
+    assert (res.exit_code, res.reason, res.launched_issue) == (
+        6,
+        "state_dir_unwritable",
+        None,
+    )
+    assert made == [_SAVED_ID]
+    assert deps.launcher.calls == [] and deps.launcher.operation_ids == []
+    assert store.saves == 1
+    assert tmp_state.load().entries == {}  # no entry, so no id on disk
+
+
+def test_a_deadline_passed_after_the_pending_save_drops_the_id_and_the_next_cycle_makes_a_new_one__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    _seed_doc(tmp_state)  # dispatch.json exists before the cycle
+    store = _SlowPendingSaveStore(tmp_state, world.clock, 121)
+    deps = replace(world.deps(tmp_path, tmp_state), store=store)
+    res = cycle.run_cycle(deps, False)
+    assert res.launched_issue is None
+    assert deps.launcher.calls == [] and deps.launcher.operation_ids == []
+    dropped = store.saved[0].entries[9].operation_id  # the pending save held it
+    assert dropped == _SAVED_ID
+    assert 9 not in store.saved[1].entries  # the restore dropped entry and id
+    assert tmp_state.load().entries == {}
+    # The next cycle (a later clock, a working store) makes and sends a fresh id.
+    launcher = FakeLauncher([launched_outcome()])
+    again, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    assert again.launched_issue == 9
+    (fresh,) = launcher.operation_ids
+    assert ORCA_ID_PATTERN.fullmatch(fresh or "") and fresh != dropped
+
+
+def _success_reply(op_id: str):
+    reply = load_fixture("orca_launch_success.json")["payload"]
+    reply["result"]["operationId"] = op_id  # the captured fixture stays as it is
+    return command_result(stdout=json.dumps(reply))
+
+
+_FIRST_SEND_REPLIES = [
+    # A fake runner that times out: the call never reaches the host.
+    pytest.param(lambda: command_result(timed_out=True), "unknown", id="timeout"),
+    pytest.param(lambda: command_result(stdout="not json"), "unknown", id="non_json"),
+    pytest.param(
+        lambda: command_result(
+            stdout=json.dumps(
+                load_fixture("orca_launch_no_operation_id.json")["payload"]
+            )
+        ),
+        "unknown",
+        id="no_reply_id",
+    ),
+    pytest.param(lambda: command_result(returncode=1), "unknown", id="non_zero_exit"),
+    pytest.param(lambda: _success_reply(_SAVED_ID), "launched", id="matching_id"),
+    pytest.param(lambda: _success_reply(_OTHER_ID), "unknown", id="mismatched_id"),
+]
+
+
+@pytest.mark.parametrize(("reply", "state"), _FIRST_SEND_REPLIES)
+def test_every_first_send_outcome_leaves_the_saved_id_in_the_entry__issue_1062(
+    tmp_path, tmp_state, gh_world, reply, state
+):
+    world = gh_world()
+    world.issue(9)
+    worktree = world.config.worktree
+    key = tuple(launch.retry_argv(ORCA_PATH, worktree, _CLAIM_9, _SAVED_ID))
+    world.runner.script[key] = reply()
+    deps = replace(
+        world.deps(tmp_path, tmp_state, launcher=launch.OrcaLauncher(world.runner)),
+        new_operation_id=lambda when: _SAVED_ID,
+    )
+    res = cycle.run_cycle(deps, False)
+    assert world.runner.unexpected == []
+    # exactly one launch call: the 14-element argv, 120 s, in the worktree
+    assert [c for c in world.runner.calls if c[0] == key] == [(key, str(worktree))]
+    assert world.runner.calls[-1][0] == key
+    # The ``gh_world`` teardown allows only the 5 to 20 s of gh, git and the probe,
+    # so the launch's own 120 s (never shortened) is taken out after the check.
+    assert world.runner.timeouts.pop() == 120.0
+    entry = _entry(tmp_state, 9)
+    assert (entry.state, entry.launches) == (state, 1)
+    assert entry.operation_id == _SAVED_ID  # a launched reply id equals it too
+    decisions = _decisions(_lines_of(tmp_state, res))
+    if state == "unknown":
+        assert (res.exit_code, res.reason) == (7, "launch_unknown")
+        assert decisions == [(9, "launch_unknown")]
+    else:
+        assert (res.exit_code, res.launched_issue) == (0, 9)
+        assert decisions == [(9, "launched")]
+    # a store reload gives an equal entry
+    tmp_state.save(tmp_state.load())
+    assert _entry(tmp_state, 9) == entry
+
+
+def test_a_dry_run_makes_no_id_and_calls_no_launcher__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    made: list[datetime] = []
+    deps = replace(
+        world.deps(tmp_path, tmp_state),
+        new_operation_id=lambda when: made.append(when) or _SAVED_ID,
+    )
+    res = cycle.run_cycle(deps, True)
+    assert res.would_launch == 9
+    assert made == []  # the id maker is never called
+    assert deps.launcher.calls == [] and deps.launcher.operation_ids == []
+    assert tmp_state.load().entries == {}
+
+
 @pytest.mark.parametrize("how", ["non_json", "timeout", "failed"])
 def test_a_failing_probe_is_exit_2_orca_not_found_and_writes_no_entry__fr013_fr014(
     tmp_path, tmp_state, gh_world, how
@@ -7478,7 +7664,11 @@ def test_retry_first_lost_then_retry_launched(tmp_path, tmp_state, gh_world, gat
     res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)  # a real first launch
     assert _decisions(_lines_of(tmp_state, res)) == [(9, "launch_unknown")]
     first = _entry(tmp_state, 9)
-    assert (first.state, first.operation_id, first.launches) == ("unknown", _OP, 1)
+    # The entry keeps the id the watcher made and sent, not the one the lost
+    # outcome carried (``_OP``), and the replay below uses that saved id.
+    (saved,) = launcher.operation_ids
+    assert saved == orca_id_at(CYCLE_NOW, 1) and saved != _OP
+    assert (first.state, first.operation_id, first.launches) == ("unknown", saved, 1)
     assert first.launch_prompt == _rprompt(9) and first.retry_at is None
 
     res, _ = _again(tmp_path, tmp_state, world, launcher)
@@ -7486,16 +7676,16 @@ def test_retry_first_lost_then_retry_launched(tmp_path, tmp_state, gh_world, gat
     assert (res.exit_code, res.launched_issue, res.attempted_issue) == (0, 9, None)
     worktree = str(world.config.worktree)
     assert launcher.retry_calls == [
-        (ORCA_PATH, worktree, _rprompt(9), _OP, cycle.LAUNCH_TIMEOUT_S)
+        (ORCA_PATH, worktree, _rprompt(9), saved, cycle.LAUNCH_TIMEOUT_S)
     ]
     assert launcher.retry_argvs == [
-        cycle.launch.retry_argv(ORCA_PATH, worktree, _rprompt(9), _OP)
+        cycle.launch.retry_argv(ORCA_PATH, worktree, _rprompt(9), saved)
     ]
     assert len(launcher.calls) == 1  # the replay is not a fresh launch
     now = world.clock.now()
     entry = _entry(tmp_state, 9)
     assert (entry.state, entry.last_reason) == ("launched", "retry_launched")
-    assert (entry.operation_id, entry.launches) == (_OP, 1)
+    assert (entry.operation_id, entry.launches) == (saved, 1)
     assert (entry.retry_at, entry.updated_at) == (now, now)
     assert entry.lease_expires_at == now + record.LEASE
     assert entry.pending_at == first.pending_at
diff --git a/tests/issue_watch/test_no_text.py b/tests/issue_watch/test_no_text.py
index 87e47e424..732b0c5ca 100644
--- a/tests/issue_watch/test_no_text.py
+++ b/tests/issue_watch/test_no_text.py
@@ -53,6 +53,7 @@ from .conftest import (
     load_fixture,
     make_config,
     marker_comment,
+    orca_id_at,
     write_scenario,
 )
 from .conftest import result as command_result
@@ -291,6 +292,16 @@ def _launched_every_time(n: int) -> LaunchOutcome:
     return LaunchOutcome("launched", f"op-test-{n:04d}", "ok")
 
 
+# The id a real-launcher scenario's cycle makes (see ``Run``); a scripted reply
+# that must end ``launched`` echoes it.
+SENT_ID = orca_id_at(CYCLE_NOW, 1)
+
+
+def _echo_sent_id(payload: dict) -> dict:
+    """The payload with its operation id replaced by the id the cycle sent."""
+    return {**payload, "result": {**payload["result"], "operationId": SENT_ID}}
+
+
 class Run:
     """One scenario's world, deps, launcher and command outputs."""
 
@@ -307,7 +318,11 @@ class Run:
         self.launcher = FakeLauncher(_launched_every_time)
         deps = self.world.deps(tmp_path, tmp_state, launcher=self.launcher)
         if sc is not None and sc.real_launcher:
-            deps = dataclasses.replace(deps, launcher=OrcaLauncher(self.spy))
+            deps = dataclasses.replace(
+                deps,
+                launcher=OrcaLauncher(self.spy),
+                new_operation_id=lambda when: SENT_ID,
+            )
         self.deps = deps
         self.config_path = write_config(tmp_path / "cfg.json", self.world.config)
         self.outputs: dict[str, str] = {}
@@ -487,10 +502,13 @@ def _build_scenarios() -> list[Scenario]:
 
 
 def _orca_reply(world: GhWorld, reply: CommandResult) -> None:
-    argv = launch.launch_argv(
+    # The cycle's first launch carries ``--retry-launch <id>``; ``Run`` pins the id
+    # maker to SENT_ID for a real-launcher scenario, so the reply is keyed by it.
+    argv = launch.retry_argv(
         ORCA_PATH,
         world.config.worktree,
         "/sc:issue --claim 7 --pipeline none --stage research",
+        SENT_ID,
     )
     world.runner.script[tuple(argv)] = reply
 
@@ -527,13 +545,17 @@ LAUNCH_SCENARIOS = [
             w,
             command_result(
                 # [UNVERIFIED, assumed shape] the reply comes from the fixture
-                # (design 636, 840) so FU-1 changes it in one place.
+                # (design 636, 840) so FU-1 changes it in one place. The fixture's
+                # fixed id is replaced by the id the cycle sent (an echo), or the
+                # launch would end ``unknown/operation_id_mismatch``.
                 stdout=json.dumps(
-                    {
-                        **load_fixture("orca_launch_success.json")["payload"],
-                        "title": SENT,
-                        "body": SENT,
-                    }
+                    _echo_sent_id(
+                        {
+                            **load_fixture("orca_launch_success.json")["payload"],
+                            "title": SENT,
+                            "body": SENT,
+                        }
+                    )
                 )
             ),
         ),
diff --git a/tests/issue_watch/test_security_invariants.py b/tests/issue_watch/test_security_invariants.py
index 7907f8344..a41a5ddd8 100644
--- a/tests/issue_watch/test_security_invariants.py
+++ b/tests/issue_watch/test_security_invariants.py
@@ -15,7 +15,9 @@ These tests pin the controls of design section 9.1 that cut across modules:
   to a REST path). ``issue_pipeline/complete.py`` (the coordinator's result comment and
   Status move) and ``issue_watch/repo_init.py`` (labels) are the only modules allowed to
   write; a scan of both packages below keeps it that way.
-- T10: the launch argv is the 12-element list of FR-013 with no extra flag.
+- T10: the launch argv is the 12-element list of FR-013 with no extra flag; the
+  cycle's first launch is the same list plus exactly ``--retry-launch <id>`` before
+  ``--json`` (issue 1062).
 
 No test sleeps, and none touches a real ``gh``, ``git`` or Orca: every cycle runs
 over a ``GhWorld`` (a scripted ``FakeRunner``) and a ``FakeClock``. The property
@@ -30,7 +32,7 @@ import random
 import re
 from collections import Counter
 from collections.abc import Callable
-from dataclasses import dataclass, replace
+from dataclasses import dataclass, field, replace
 from datetime import timedelta
 from pathlib import Path
 
@@ -42,6 +44,7 @@ from superclaude.cli.issue_watch.launch import (
     build_claim_prompt,
     launch_argv,
 )
+from superclaude.cli.issue_watch.predicates import ORCA_ID_PATTERN
 
 from .conftest import (
     APPROVER_ID,
@@ -248,8 +251,15 @@ def _literal_launch(
     worktree: object,
     n: int,
     tail: str = "--pipeline none --stage research",
+    op_id: str | None = None,
 ) -> tuple[str, ...]:
-    """The FR-013 launch argv written out in full (T10), not built by the source."""
+    """The FR-013 launch argv written out in full (T10), not built by the source.
+
+    Without ``op_id`` it is the 12-element list. With one it is the 14-element list
+    of the cycle's first launch: the one extra pair ``--retry-launch <id>`` sits
+    before ``--json`` (issue 1062).
+    """
+    extra = () if op_id is None else ("--retry-launch", op_id)
     return (
         orca,
         "agent",
@@ -262,6 +272,7 @@ def _literal_launch(
         "terminal",
         "--prompt",
         f"/sc:issue --claim {n} {tail}",
+        *extra,
         "--json",
     )
 
@@ -362,11 +373,17 @@ def classify_argv(argv: object, worktree: object) -> str:
     assert os.path.isabs(argv[0]), shown
     if argv[1:] == ["skills", "list", "--json"]:
         return "probe"
-    assert len(argv) == 12 and argv[1:3] == ["agent", "launch"], shown
+    # 12 elements (the legacy form), or 14 with exactly ``--retry-launch <id>``.
+    assert len(argv) in (12, 14) and argv[1:3] == ["agent", "launch"], shown
     prompt = argv[10]
     assert is_claim_prompt(prompt), shown
     n, tail = prompt.split(" ", 3)[2], prompt.split(" ", 3)[3]
-    assert tuple(argv) == _literal_launch(argv[0], worktree, int(n), tail), shown
+    op_id = None
+    if len(argv) == 14:
+        assert argv[11] == "--retry-launch", shown
+        assert ORCA_ID_PATTERN.fullmatch(argv[12]), shown
+        op_id = argv[12]
+    assert tuple(argv) == _literal_launch(argv[0], worktree, int(n), tail, op_id), shown
     return "launch"
 
 
@@ -380,6 +397,7 @@ class Ran:
     forms: list[str]
     argvs: list[tuple[str, ...]]
     launches: list[tuple[str, ...]]
+    op_ids: list[str] = field(default_factory=list)  # the ids the cycle made, in order
 
     @property
     def lines(self) -> list[dict]:
@@ -409,20 +427,37 @@ def run_world(
 
     ``build`` adds the issues. A launch reply is scripted for each issue under
     the literal argv, so a launch argv that differs from FR-013 is an unscripted
-    argv (exit 99, a failed run).
+    argv (exit 99, a failed run). The cycle's first launch is the 14-element list
+    with ``--retry-launch <id>``; the id maker is wrapped so the scripted success
+    reply echoes the id the cycle just made (a reply with another id would end
+    ``unknown/operation_id_mismatch``). The captured fixture stays as it is: the
+    reply is derived from it here.
     """
     root.mkdir(parents=True, exist_ok=True)
     store = record.init_state(root / "state", FIXED_NOW)
     config = make_config(root, **(config_over or {}))
     world = GhWorld(FakeClock(CYCLE_NOW), config, **world_kwargs)
     build(world)
-    reply = load_fixture("orca_launch_success.json")["payload"]
-    for n in world.issues:
-        if not is_claim_number(n):
-            continue
-        key = _literal_launch(ORCA_PATH, config.worktree, n)
-        world.runner.script[key] = command_result(stdout=json.dumps(reply), argv=key)
-    deps = world.deps(root, store, launcher=OrcaLauncher(world.runner))
+    op_ids: list[str] = []
+
+    def make_id(when):
+        op_id = orca_id_at(when, len(op_ids) + 1)
+        op_ids.append(op_id)
+        reply = load_fixture("orca_launch_success.json")["payload"]
+        reply["result"]["operationId"] = op_id
+        for n in world.issues:
+            if not is_claim_number(n):
+                continue
+            key = _literal_launch(ORCA_PATH, config.worktree, n, op_id=op_id)
+            world.runner.script[key] = command_result(
+                stdout=json.dumps(reply), argv=key
+            )
+        return op_id
+
+    deps = replace(
+        world.deps(root, store, launcher=OrcaLauncher(world.runner)),
+        new_operation_id=make_id,
+    )
     res = cycle.run_cycle(deps, dry_run)
 
     assert not world.runner.unexpected, f"unscripted argv: {world.runner.unexpected}"
@@ -438,7 +473,7 @@ def run_world(
         else:
             assert 5.0 <= seconds <= 20.0 and cwd is None, (argv, seconds, cwd)
     launches = [a for a, f in zip(argvs, forms) if f == "launch"]
-    return Ran(res, world, store, forms, argvs, launches)
+    return Ran(res, world, store, forms, argvs, launches, op_ids)
 
 
 # -- the five scenarios of the argv scan --------------------------------------
@@ -1031,7 +1066,8 @@ def test_the_graphql_constants_take_the_repository_as_variables_and_only_read(na
 
 
 # ==============================================================================
-# T10: the launch argv is the 12-element list of FR-013
+# T10: the launch argv is the 12-element list of FR-013; the cycle's first launch
+# adds exactly one flag pair, ``--retry-launch <id>`` before ``--json`` (14 elements)
 # ==============================================================================
 
 
@@ -1071,6 +1107,10 @@ def test_launch_argv_is_the_twelve_element_list_with_no_extra_flag(orca, worktre
 def test_the_launch_the_cycle_makes_is_the_literal_argv_in_the_worktree(tmp_path):
     ran = run_world(tmp_path, lambda w: w.issue(9))
     worktree = ran.world.config.worktree
+    assert len(ran.op_ids) == 1
+    op_id = ran.op_ids[0]
+    assert ORCA_ID_PATTERN.fullmatch(op_id)
+    assert re.fullmatch(r"\d{13}-[0-9a-f]{32}", op_id)
     assert ran.launches == [
         (
             ORCA_PATH,
@@ -1084,10 +1124,15 @@ def test_the_launch_the_cycle_makes_is_the_literal_argv_in_the_worktree(tmp_path
             "terminal",
             "--prompt",
             "/sc:issue --claim 9 --pipeline none --stage research",
+            "--retry-launch",
+            op_id,
             "--json",
         )
     ]
-    assert len(ran.launches[0]) == 12
+    assert len(ran.launches[0]) == 14
+    # the id the cycle sent is the id it saved, and the reply echoed it
+    entry = ran.store.load().entries[9]
+    assert (entry.state, entry.operation_id) == ("launched", op_id)
     assert [cwd for argv, cwd in ran.world.runner.calls if "launch" in argv] == [
         str(worktree)
     ]

Codegraph context
index_state: fresh
checked_at: 2026-12-11T18:31:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff (Grep floor, word-boundary search of src/ and tests/ for each changed symbol; files in the touched set are left out):
- symbol _launch:
    tests/unit/test_ccsession_tiers.py:405:def _launch(
    tests/unit/test_ccsession_tiers.py:429:    """The environment of _launch: a fake claude that writes seen.json and a fake running shim."""
    tests/unit/test_ccsession_tiers.py:498:    rc, out, err, seen = _launch(tmp_path, "work")
    tests/unit/test_ccsession_tiers.py:623:    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "tier0")
    tests/unit/test_ccsession_tiers.py:627:    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "1A")
    tests/unit/test_ccsession_tiers.py:629:    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "tier4")
    tests/unit/test_ccsession_tiers.py:631:    rc, _, err, seen = _launch(tmp_path, "work", "--model", "gpt-6-astra")
    tests/unit/test_ccsession_tiers.py:636:    rc, _, err, seen = _launch(tmp_path, "work", "--model", "claude-opus-5-5")
    tests/unit/test_ccsession_tiers.py:639:    rc, _, err, seen = _launch(tmp_path, "work", "--model", "brand-new-model")
    tests/unit/test_ccsession_tiers.py:664:    rc, _, err, seen = _launch(tmp_path, "work", "--model", model)
    tests/unit/test_ccsession_tiers.py:674:    rc, _, err, seen = _launch(
    tests/unit/test_ccsession_tiers.py:693:    rc, _, err, control = _launch(tmp_path, "work", "--tier", "tier0")
    tests/unit/test_ccsession_tiers.py:695:    rc, _, err, opted_in = _launch(
    tests/unit/test_ccsession_tiers.py:708:    rc, _, err, seen = _launch(tmp_path, "work", "--profile", "gpt", "--shim")
    tests/unit/test_ccsession_tiers.py:711:    rc, _, err, seen = _launch(tmp_path, "work", "--tier", "tier7")
    tests/unit/test_ccsession_tiers.py:714:    rc, _, err, seen = _launch(tmp_path, "work", defaults=broken)
    tests/unit/test_ccsession_tiers.py:720:        rc, out, err, seen = _launch(
    tests/unit/test_ccsession_tiers.py:727:        rc, _, err, seen = _launch(
    tests/unit/test_ccsession_tiers.py:732:        rc, _, err, _ = _launch(tmp_path, "work", "--tier", "tier2", defaults=defaults)
    tests/unit/test_ccsession_tiers.py:737:    rc, out, err, _ = _launch(tmp_path, "--help")
    tests/unit/test_ccsession_tiers.py:741:    rc, out, _, _ = _launch(tmp_path, "--help", defaults=None)
    tests/unit/test_ccsession_tiers.py:1477:    rc, _, err, seen = _launch(tmp_path, "work", CCSESSION_COMPACT_WINDOW="300000")
    tests/unit/test_ccsession_tiers.py:1624:    rc, _, err, seen = _launch(tmp_path, "work", "--profile", "mine")
    tests/unit/test_ccsession_tiers.py:1949:    rc, _, err, seen = _launch(tmp_path, "work", defaults=text)
    tests/unit/test_ccsession_tiers.py:1955:    rc, _, err, seen = _launch(tmp_path, "work", defaults=bad)
- symbol _write_pending:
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
