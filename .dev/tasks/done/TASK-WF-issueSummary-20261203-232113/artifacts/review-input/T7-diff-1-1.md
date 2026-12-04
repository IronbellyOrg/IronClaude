diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index ac5a22a48..e5f6de5c1 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -962,6 +962,7 @@ class _Cycle:
         self.login: str | None = None
         self.account_id: int | None = None
         self.approvers: frozenset[int] = frozenset()
+        self.approvers_commit: str | None = None  # source mode: the branch tip read
         self.snapshot = predicates.ApproverSnapshot.static(
             (), deps.config.approval_excluded_ids
         )
@@ -1147,6 +1148,35 @@ class _Cycle:
             self._stopped(stop.reason)
         self._commit()
 
+    def _load_source_approvers(self) -> None:
+        """Source mode: read the approvers list once, as one shared call (issue 900).
+
+        A refusal stops the cycle with its closed reason. A saved copy inside the
+        stale window is used with one ``approvers_stale`` warning. A dry-run saves
+        no copy. File mode has already read its file in ``run``.
+        """
+        config = self.deps.config
+        if config.approvers_source is None:
+            return
+        try:
+            got = load_approvers(
+                config,
+                self.deps.runner,
+                self._tf_shared,
+                self.now(),
+                write_cache=not self.dry_run,
+            )
+        except ConfigError as exc:
+            raise _Stop(exc.reason) from None
+        self.approvers = got.ids
+        self.approvers_commit = got.commit
+        if got.origin == "stale":
+            self._warn(
+                "approvers_stale",
+                approvers_commit=got.commit,
+                approvers_age_s=got.age_s,
+            )
+
     def _steps(self) -> None:
         if self.deps.store.disabled():
             raise _Stop("disabled")
@@ -1159,6 +1189,7 @@ class _Cycle:
             raise _Stop("gh_timeout")
         if not self._origin_ok(timeout):
             raise _Stop("origin_mismatch")
+        self._load_source_approvers()
         # One role read per cycle, in memory only. A failed read leaves a snapshot
         # that denies a role-only actor; it never stops the cycle (FR-018).
         launch_ids = frozenset(
@@ -2117,6 +2148,7 @@ class _Cycle:
             duration_ms=int(self.deadline.elapsed() * 1000),
             discovery_count=self.discovery_count,
             clock_skew_s=self.clock_skew_s,
+            approvers_commit=self.approvers_commit,
         )
         lines = (*self.lines, cycle)
         try:

diff --git a/tests/issue_watch/conftest.py b/tests/issue_watch/conftest.py
index d97e0ea06..21b83904a 100644
--- a/tests/issue_watch/conftest.py
+++ b/tests/issue_watch/conftest.py
@@ -638,7 +638,8 @@ class GhWorld:
 
     ``fail(call, how)`` makes a call fail and ``on(call, fn)`` runs ``fn`` when
     it is made. ``call`` is ``user``, ``discover``, ``origin``, ``probe``,
-    ``events``, ``comments``, ``edits``, ``items``, ``status_events`` or
+    ``approvers`` (source mode only; it serves ``approvers_text`` at
+    ``approvers_commit``), ``events``, ``comments``, ``edits``, ``items``, ``status_events`` or
     ``reread``; the last six take an issue number or None for every issue.
     """
 
@@ -658,6 +659,9 @@ class GhWorld:
         self.which = default_which if which is None else which
         self.runner = FakeRunner() if runner is None else runner
         self.skew_s = 0.0
+        # Source mode (issue 900): the list file and branch tip the approvers call serves.
+        self.approvers_text = f"# approvers\n{APPROVER_ID}\n"
+        self.approvers_commit = "c" * 40
         self.date_text: str | None = None
         self.user_retry_after: str | None = "120"
         self.origin_url = (
@@ -822,6 +826,10 @@ class GhWorld:
         launch.find_orca(probe, which=self.which, timeout=1.0)
         for argv in probe.argvs:
             script[argv] = self._served("probe", None, self._probe_reply)
+        source = cfg.approvers_source
+        if source is not None:
+            argv = github.argv_approvers_source(source.repo, source.branch, source.path)
+            script[tuple(argv)] = self._served("approvers", None, self._approvers_reply)
 
     def _register_issue(self, n: int) -> None:
         script, repo = self.runner.script, self.config.repo
@@ -901,6 +909,21 @@ class GhWorld:
         # The shape install_user_setup._find_orca reads: a list of named topics.
         return self._ok(argv, {"topics": [{"name": "orca-cli"}]})
 
+    def _approvers_reply(self, argv: tuple[str, ...]) -> CommandResult:
+        text = self.approvers_text
+        blob = {
+            "text": text,
+            "oid": "d" * 40,
+            "byteSize": len(text.encode("utf-8")),
+            "isBinary": False,
+            "isTruncated": False,
+        }
+        repository = {
+            "object": blob,
+            "ref": {"target": {"oid": self.approvers_commit}},
+        }
+        return self._ok(argv, {"data": {"repository": repository}})
+
     def _discovery_reply(self, argv: tuple[str, ...]) -> CommandResult:
         template = load_fixture("gh_issue_list.json")["payload"][0]
         items: list[dict] = []

diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 18ac034d1..2ce094c72 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -8435,6 +8435,117 @@ def test_roles_off_makes_no_role_read__t_off(tmp_path, tmp_state, gh_world):
     assert not any("collaborators" in " ".join(a) for a, _ in world.runner.calls)
 
 
+# -- source mode: the list is read from the trusted branch (issue 900, Task 7) ---
+
+
+def _source_world(gh_world, tmp_path, **config_over):
+    config = make_config(
+        tmp_path, approvers_file=None, approvers_source=SRC, **config_over
+    )
+    return gh_world(config=config)
+
+
+def _warnings_of(lines, reason):
+    return [w for w in _of_kind(lines, "warning") if w["reason"] == reason]
+
+
+def test_source_mode_accepts_a_listed_approver_and_refuses_an_unlisted_one__issue900(
+    tmp_path, tmp_state, gh_world
+):
+    world = _source_world(gh_world, tmp_path)
+    world.issue(10, events=_ev(world, approver=777))  # not on the list
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(10, "not_approved")]
+    assert _entry(tmp_state, 10) is None
+    world.issue(9, events=_ev(world))  # APPROVER_ID is on the list
+    world.clock.advance(60)
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert (9, "launched") in _decisions(_lines_of(tmp_state, res))
+
+
+def test_source_mode_cycle_line_names_the_commit_and_costs_one_call__issue900(
+    tmp_path, tmp_state, gh_world
+):
+    off = gh_world()
+    off.issue(9)
+    off_res, _ = _run(tmp_path, tmp_state, off)
+    off_line = _the_cycle_line(_lines_of(tmp_state, off_res))
+    assert "approvers_commit" not in off_line  # file mode: unchanged lines
+    state2 = record.init_state(tmp_path / "state2", FIXED_NOW)
+    world = _source_world(gh_world, tmp_path)
+    world.issue(9)
+    res = cycle.run_cycle(world.deps(tmp_path, state2), False)
+    line = _the_cycle_line(_lines_of(state2, res))
+    assert line["approvers_commit"] == world.approvers_commit
+    assert line["gh_calls"] == off_line["gh_calls"] + 1
+    assert len(world.gh_argvs) == len(off.gh_argvs) + 1
+
+
+def test_source_mode_failed_fetch_without_a_copy_stops_the_cycle__issue900(
+    tmp_path, tmp_state, gh_world
+):
+    world = _source_world(gh_world, tmp_path)
+    world.issue(9)
+    world.fail("approvers", "failed", times=None)
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert (res.exit_code, res.reason) == (3, "approvers_unreadable")
+    assert res.launched_issue is None
+    assert _decisions(_lines_of(tmp_state, res)) == []
+    assert "approvers_commit" not in _the_cycle_line(_lines_of(tmp_state, res))
+
+
+def test_source_mode_bad_list_text_without_a_copy_is_exit_2__issue900(
+    tmp_path, tmp_state, gh_world
+):
+    world = _source_world(gh_world, tmp_path)
+    world.issue(9)
+    world.approvers_text = "octocat\n"
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert (res.exit_code, res.reason) == (2, "approvers_invalid")
+    assert res.launched_issue is None
+
+
+def test_source_mode_saved_copy_inside_the_window_warns_once_and_goes_on__issue900(
+    tmp_path, tmp_state, gh_world
+):
+    world = _source_world(gh_world, tmp_path)
+    world.issue(9, events=_ev(world))
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+    world.fail("approvers", "failed", times=None)
+    world.issue(10, events=_ev(world))
+    world.clock.advance(120)
+    res, _ = _run(tmp_path, tmp_state, world)
+    lines = _lines_of(tmp_state, res)
+    (warn,) = _warnings_of(lines, "approvers_stale")
+    assert warn["approvers_commit"] == world.approvers_commit
+    assert warn["approvers_age_s"] == 120
+    assert res.exit_code == 0
+    assert _the_cycle_line(lines)["approvers_commit"] == world.approvers_commit
+    assert (10, "launched") in _decisions(lines)  # the copy still approves 1001
+
+
+def test_source_mode_saved_copy_past_the_window_stops_the_cycle__issue900(
+    tmp_path, tmp_state, gh_world
+):
+    world = _source_world(gh_world, tmp_path)
+    _run(tmp_path, tmp_state, world)
+    world.fail("approvers", "failed", times=None)
+    world.clock.advance(cycle.APPROVERS_STALE_S + 1)
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert (res.exit_code, res.reason) == (3, "approvers_unreadable")
+
+
+def test_source_mode_dry_run_writes_no_copy__issue900(tmp_path, tmp_state, gh_world):
+    world = _source_world(gh_world, tmp_path)
+    world.issue(9)
+    res, _ = _run(tmp_path, tmp_state, world, dry_run=True)
+    assert _the_cycle_line(_lines_of(tmp_state, res))["approvers_commit"]
+    assert not (tmp_state.state_dir / cycle.APPROVERS_CACHE_FILE).exists()
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert (tmp_state.state_dir / cycle.APPROVERS_CACHE_FILE).exists()
+
+
 def test_roles_on_costs_exactly_two_more_gh_calls_for_one_candidate__t_cost(
     tmp_path, tmp_state, gh_world
 ):


Codegraph context
index_state: error
checked_at: 2026-12-04T03:58:13Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-900
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-900
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor. Dependents not in the diff:
Dependents of the changed code that are not in this task's touched source file (cycle.py is the only product file; tests/issue_watch/conftest.py and test_cycle.py are test files):
- _Cycle.run (cycle.py, unchanged) still calls validate_setup, so a file-mode cycle behaves as before; in source mode validate_setup returns an empty id set (Task 6) and _Cycle._steps now fills self.approvers through _load_source_approvers before the role read.
- audit.cycle_line gets the new optional approvers_commit keyword from _conclude only; the key is absent for file mode (self.approvers_commit stays None), so every existing cycle line is unchanged.
- run_cycle callers (cli.py once, first_run.py, the tests) are unchanged: the result type and the exit codes (2 for approvers_invalid, 3 for approvers_unreadable) come from the Task 5 reason table.
- tests/issue_watch/conftest.py GhWorld is used by many cycle tests; the new approvers script entry is registered only when the config has approvers_source, so file-mode worlds are unchanged.
- status and slo readers (cycle.status_report, slo_report) read reasons through audit.REASONS; both new reasons are table rows, so they keep working.
