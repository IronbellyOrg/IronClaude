bd460137637101fbd97b7af538f3a1b76121234d
Review one task for spec compliance.

Task brief: ## Task 8: Add the one-time legacy relaunch when the host refuses the replay marker locally

Depends on: Task 7

In `_launch` in `src/superclaude/cli/issue_watch/cycle.py`, branch first on `outcome.kind == "unknown" and outcome.detail == "replay_refused_locally"`. The Orca CLI throws this refusal before any host call (`/opt/Orca/resources/app.asar.unpacked/out/cli/agent-launch-request.js`, lines 81-83), so nothing was started and a legacy launch cannot duplicate. The fallback, in order: clear the id by restoring `before_pending` and running `_write_pending` again with `replace(ctx, operation_id=None)`, which repeats the seen-status write that `_launch` makes after `mark_pending` (issue 891), so no field of the entry except `operation_id` differs; if that `_save()` raises (`_Stop("state_dir_unwritable")`, `cycle.py:1045-1050`) no further launcher call is made; then check `self.deadline.launch_allowed()` (`cycle.py:834`): if False, restore `before_pending`, save, set `c.marked = False` and raise `_Skip("budget_exhausted")`, as the existing cut-off path does; then make exactly one launcher call with `operation_id=None` (today's 12-element argv). Its outcome goes through the same three-way branch as a normal first send, and an `unknown` there calls `mark_unknown` on an entry with no id, so it ends `unknown` with no id as today. Any other failure of the first send keeps the saved id and ends `unknown`. There is no probe of host capability and no second fallback. `launch_allowed()` is enough as the time cap because `DEADLINE_TOTAL_S - LAUNCH_CUTOFF_S >= LAUNCH_TIMEOUT_S` (`cycle.py:41, 43, 40`). Add an assumed-shape fixture under `tests/issue_watch/fixtures/_assumed_shape/` for the refusal reply, built from the source text and labelled assumed, not captured.

Acceptance criteria:
T8.AC1: Tests in `tests/issue_watch/test_cycle.py`: after the refusal the entry, field by field, equals the entry before clearing except `operation_id`; exactly two launcher calls are made (the first with the id, the second with None) and the second succeeds as `launched`; a legacy launch that times out ends `unknown` with no id; a fake clock past the cut-off after the refusal makes zero further launcher calls and ends `budget_exhausted` with the earlier document restored; a failed save while clearing makes zero further launcher calls.
T8.AC2: A refusal with different wording ends `unknown` with the saved id kept and exactly one launcher call.
T8.AC3: A test pins `DEADLINE_TOTAL_S - LAUNCH_CUTOFF_S >= LAUNCH_TIMEOUT_S` so the equivalence with `launch_allowed()` cannot break unnoticed.
T8.AC4: The fixture file carries the marker that it is assumed, `tests/issue_watch/test_no_text.py` and `tests/issue_watch/test_launch.py` still pass, and the full `tests/issue_watch` suite is green.
Global constraints: ## Constraints

- Scope: Component B of the source design (its Stage 3, the build), its documentation changes (section 3.7) and the written procedure for the post-build smoke. Component A (the live-test harness) and Stage 2 (the owner's ruling `build`) are already delivered: the harness and evidence are in `.dev/issues/1062/live-test/`, and the three PASS rows and the `Ruling:` line are in `docs/designs/issue-watcher-live-test.md`. No task edits those files except the additive lines of Task 10 and the record entry and heading rename of Task 11.
- `AUTO_RETRY_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` stays False and `tests/issue_watch/test_auto_retry_gate.py` stays unedited and green.
- No config key, environment switch or toggle is added. `src/superclaude/cli/issue_watch/defaults.py` is not changed, `SCHEMA_VERSION` in `record.py` stays 3, and no reason is added to the closed audit reason table (`launch_unknown` already covers every `unknown` branch).
- Module boundaries stay as `tests/issue_watch/test_module_boundaries.py` has them: `launch.py` imports only `runner` and `_ORCA_CLIS` from `superclaude.cli.install_user_setup` besides the standard library, and `record.py` imports from `predicates` only.
- Python work uses `uv run` only (`uv run pytest tests/issue_watch -q`) and `make lint`. Each task writes its failing test first and ends with the suite green, except that Task 7 states when the suite turns green.
- A client-made operation id is observed behaviour with source support, not a promised Orca contract. The plan holds the post-build smoke as the last task (Task 11), which starts only after a run approval given in chat; no other task starts a real Orca session or touches the production cron. Task 10 writes its procedure only.
- Revert units: Tasks 1 and 2 revert alone. Tasks 3 and 4 revert together. Tasks 5 to 9 are one revert unit, because reverting only the launcher would leave saved ids that were never sent and `status` would print a replay for them.
Start sha: bd460137637101fbd97b7af538f3a1b76121234d
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index 1befe1759..f30fbd100 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -1908,6 +1908,17 @@ class _Cycle:
         outcome = d.launcher.launch(
             orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S, operation_id=op_id
         )
+        if outcome.kind == "unknown" and outcome.detail == "replay_refused_locally":
+            # The Orca CLI refused the id before any host call: nothing started, so
+            # one send without it cannot duplicate. The entry loses only its id; the
+            # cut-off check inside _write_pending guards the second call.
+            self._set(before_pending)
+            self._write_pending(
+                c, item, replace(ctx, operation_id=None), now, before_pending
+            )
+            outcome = d.launcher.launch(
+                orca, cfg.worktree, prompt, LAUNCH_TIMEOUT_S, operation_id=None
+            )
         now = self.now()  # a fresh reading taken after the launcher returned
         if outcome.kind == "launched":
             op = outcome.operation_id or ""
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 2a1ed1279..ccfdb0c32 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -9413,3 +9413,211 @@ def test_fake_launcher_records_the_operation_id_and_a_14_element_argv__i1062():
     assert fake.argvs[0][fake.argvs[0].index("--retry-launch") + 1] == op_id
     assert len(fake.argvs[1]) == 12
     assert all(len(call) == 4 for call in fake.calls)
+
+
+# ==============================================================================
+# Task 8 (issue 1062): one legacy relaunch when the host refuses the replay marker
+# locally (nothing was started, so a send without the id cannot duplicate)
+# ==============================================================================
+
+
+def _refusal_outcome(sent_id: str = _SAVED_ID) -> LaunchOutcome:
+    """The ``unknown``/``replay_refused_locally`` outcome of the assumed refusal reply."""
+    fixture = load_fixture("orca_launch_replay_refused_locally.json")
+    return launch.outcome_of(
+        command_result(
+            stdout=json.dumps(fixture["payload"]), returncode=fixture["exit"]
+        ),
+        sent_id=sent_id,
+    )
+
+
+def _on_disk(tmp_state) -> dict:
+    return json.loads((tmp_state.state_dir / "dispatch.json").read_text("utf-8"))
+
+
+class _FailSecondPendingSave:
+    """A ``Store`` over ``real`` whose second save of a pending issue-9 entry raises."""
+
+    def __init__(self, real) -> None:
+        self._real = real
+        self.pending_saves = 0
+
+    def __getattr__(self, name):
+        return getattr(self._real, name)
+
+    def save(self, doc) -> None:
+        entry = doc.entries.get(9)
+        if entry is not None and entry.state == "pending":
+            self.pending_saves += 1
+            if self.pending_saves == 2:
+                raise OSError("fake: disk full")
+        self._real.save(doc)
+
+
+def test_the_refusal_outcome_is_the_local_refusal_from_the_assumed_fixture__issue_1062():
+    got = _refusal_outcome()
+    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
+
+
+def test_a_local_replay_refusal_clears_the_id_and_relaunches_once_without_it__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    seen: list[dict] = []
+    launcher = FakeLauncher(
+        [_refusal_outcome(), launched_outcome()],
+        on_call=lambda: seen.append(_on_disk(tmp_state)),
+    )
+    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    assert (res.exit_code, res.launched_issue) == (0, 9)
+    # exactly two calls: the first with the saved id (14 elements), then none (12)
+    assert launcher.operation_ids == [_SAVED_ID, None]
+    assert [len(a) for a in launcher.argvs] == [14, 12]
+    assert launcher.calls[0] == launcher.calls[1]  # same orca, worktree, prompt, 120 s
+    # the entry written for the second call equals the first, whole document and
+    # every field, except operation_id (the seen-status write is repeated too)
+    first, second = seen
+    assert first["entries"]["9"]["operation_id"] == _SAVED_ID
+    assert second["entries"]["9"]["operation_id"] is None
+    assert second["entries"]["9"]["state"] == "pending"
+    first["entries"]["9"]["operation_id"] = None
+    assert first == second
+    entry = _entry(tmp_state, 9)
+    assert (entry.state, entry.launches) == ("launched", 1)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "launched")]
+
+
+def test_the_legacy_relaunch_goes_through_the_real_launcher_argvs__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    worktree = world.config.worktree
+    with_id = tuple(launch.retry_argv(ORCA_PATH, worktree, _CLAIM_9, _SAVED_ID))
+    legacy = tuple(launch.launch_argv(ORCA_PATH, worktree, _CLAIM_9))
+    fixture = load_fixture("orca_launch_replay_refused_locally.json")
+    world.runner.script[with_id] = command_result(
+        stdout=json.dumps(fixture["payload"]), returncode=fixture["exit"]
+    )
+    world.runner.script[legacy] = command_result(
+        stdout=json.dumps(load_fixture("orca_launch_success.json")["payload"])
+    )
+    deps = replace(
+        world.deps(tmp_path, tmp_state, launcher=launch.OrcaLauncher(world.runner)),
+        new_operation_id=lambda when: _SAVED_ID,
+    )
+    res = cycle.run_cycle(deps, False)
+    assert world.runner.unexpected == []
+    sent = [c[0] for c in world.runner.calls if c[0] in (with_id, legacy)]
+    assert sent == [with_id, legacy]
+    assert (len(with_id), len(legacy)) == (14, 12)
+    assert world.runner.timeouts[-2:] == [120.0, 120.0]
+    del world.runner.timeouts[-2:]  # the teardown allows only the 5 to 20 s calls
+    assert (res.exit_code, res.launched_issue) == (0, 9)
+    assert _entry(tmp_state, 9).state == "launched"
+
+
+@pytest.mark.parametrize(
+    ("second", "state", "reason"),
+    [
+        pytest.param(
+            lambda: launch.outcome_of(command_result(timed_out=True)),
+            "unknown",
+            "launch_unknown",
+            id="timeout",
+        ),
+        pytest.param(spawn_error_outcome, "abandoned", "spawn_error", id="spawn_error"),
+    ],
+)
+def test_a_failed_legacy_relaunch_ends_with_no_id__issue_1062(
+    tmp_path, tmp_state, gh_world, second, state, reason
+):
+    world = gh_world()
+    world.issue(9)
+    launcher = FakeLauncher([_refusal_outcome(), second()])
+    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    assert (res.exit_code, res.reason, res.launched_issue) == (7, reason, None)
+    assert launcher.operation_ids == [_SAVED_ID, None]  # no third call
+    entry = _entry(tmp_state, 9)
+    assert (entry.state, entry.launches, entry.last_reason) == (state, 1, reason)
+    assert entry.operation_id is None
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, reason)]
+    # a store reload gives an equal entry
+    tmp_state.save(tmp_state.load())
+    assert _entry(tmp_state, 9) == entry
+
+
+def test_a_deadline_passed_after_the_refusal_makes_no_second_call__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    _seed_doc(tmp_state)  # dispatch.json exists before the cycle
+    before = tmp_state.load()
+    store = _SlowPendingSaveStore(tmp_state, world.clock, 0)
+    launcher = FakeLauncher(
+        [_refusal_outcome()], on_call=lambda: world.clock.advance(121)
+    )
+    deps = replace(world.deps(tmp_path, tmp_state, launcher=launcher), store=store)
+    res = cycle.run_cycle(deps, False)
+    assert res.exit_code == 0 and res.launched_issue is None
+    assert launcher.operation_ids == [_SAVED_ID]  # zero further launcher calls
+    pending = [d for d in store.saved if 9 in d.entries]
+    assert [d.entries[9].operation_id for d in pending] == [_SAVED_ID, None]
+    restored = store.saved[store.saved.index(pending[-1]) + 1]  # the undo's save
+    assert 9 not in restored.entries  # the earlier document, no entry and no id
+    assert restored == replace(before, seen_status=restored.seen_status)
+    (decision,) = _of_kind(_lines_of(tmp_state, res), "decision")
+    assert (decision["issue"], decision["reason"]) == (9, "budget_exhausted")
+    assert "state" not in decision
+    stored = tmp_state.load()
+    assert stored.entries == {} and 9 not in stored.considered
+
+
+def test_a_failed_save_while_clearing_the_id_makes_no_second_call__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    store = _FailSecondPendingSave(tmp_state)
+    launcher = FakeLauncher([_refusal_outcome()])
+    deps = replace(world.deps(tmp_path, tmp_state, launcher=launcher), store=store)
+    res = cycle.run_cycle(deps, False)
+    assert (res.exit_code, res.reason, res.launched_issue) == (
+        6,
+        "state_dir_unwritable",
+        None,
+    )
+    assert store.pending_saves == 2
+    assert launcher.operation_ids == [_SAVED_ID]  # zero further launcher calls
+    assert _entry(tmp_state, 9).operation_id == _SAVED_ID  # the file is as it was
+
+
+def test_a_refusal_with_other_wording_keeps_the_id_and_makes_one_call__issue_1062(
+    tmp_path, tmp_state, gh_world
+):
+    world = gh_world()
+    world.issue(9)
+    fixture = load_fixture("orca_launch_replay_refused_locally.json")
+    reworded = json.dumps(fixture["payload"]).replace(
+        "This host cannot replay", "This machine is unable to replay"
+    )
+    other = launch.outcome_of(
+        command_result(stdout=reworded, returncode=fixture["exit"]),
+        sent_id=_SAVED_ID,
+    )
+    assert other == LaunchOutcome("unknown", None, "op_unknown")
+    launcher = FakeLauncher([other])
+    res, _ = _run(tmp_path, tmp_state, world, launcher=launcher)
+    assert (res.exit_code, res.reason) == (7, "launch_unknown")
+    assert launcher.operation_ids == [_SAVED_ID]
+    entry = _entry(tmp_state, 9)
+    assert (entry.state, entry.launches) == ("unknown", 1)
+    assert entry.operation_id == _SAVED_ID
+
+
+def test_the_launch_cutoff_leaves_room_for_one_more_launch_call__issue_1062():
+    # launch_allowed() alone caps the legacy relaunch only while this holds
+    assert cycle.DEADLINE_TOTAL_S - cycle.LAUNCH_CUTOFF_S >= cycle.LAUNCH_TIMEOUT_S
diff --git a/tests/issue_watch/test_github.py b/tests/issue_watch/test_github.py
index 36ff9c7ee..399190753 100644
--- a/tests/issue_watch/test_github.py
+++ b/tests/issue_watch/test_github.py
@@ -710,7 +710,7 @@ def test_user_reads_login_id_and_date_from_the_g1_fixture__fr002(fake_runner) ->
 def test_every_assumed_shape_fixture_parses_and_is_labelled() -> None:
     """Stands in for the check-json hook that is not installed locally."""
     files = sorted(FIXTURES.glob("*.json"))
-    assert len(files) == 25  # the two launch replies of the live test are captured
+    assert len(files) == 26  # the two launch replies of the live test are captured
     for path in files:
         data = json.loads(path.read_text(encoding="utf-8"))
         assert data["_assumed_shape"] is True, path.name
diff --git a/tests/issue_watch/fixtures/_assumed_shape/orca_launch_replay_refused_locally.json b/tests/issue_watch/fixtures/_assumed_shape/orca_launch_replay_refused_locally.json
new file mode 100644
index 000000000..d6abbd661
--- /dev/null
+++ b/tests/issue_watch/fixtures/_assumed_shape/orca_launch_replay_refused_locally.json
@@ -0,0 +1,17 @@
+{
+  "_assumed_shape": true,
+  "source": "/opt/Orca/resources/app.asar.unpacked/out/cli/agent-launch-request.js lines 81-83 (callAgentLaunch: the RuntimeClientError thrown when a launch carries an operation id and the host lacks the replay capability) and cli-error.js lines 112-126 (the --json error envelope): UNVERIFIED",
+  "note": "The reply is assumed, not captured: built from the Orca source text, never seen from a real host. The CLI throws this refusal before any host call, so nothing was started. The envelope is the one cli-error.js prints for a local RuntimeClientError (code, message, data); data and _meta are guessed. The code text and the sentence 'This host cannot replay' are what launch.outcome_of reads; a changed wording leaves an ordinary op_unknown outcome.",
+  "exit": 1,
+  "payload": {
+    "id": "local",
+    "ok": false,
+    "error": {
+      "code": "agent_session_operation_unknown",
+      "message": "This host cannot replay the earlier launch. Return to the original execution host; do not retry without --retry-launch."
+    },
+    "_meta": {
+      "runtimeId": null
+    }
+  }
+}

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
- symbol replay_refused_locally:
    src/superclaude/cli/issue_watch/launch.py:172:        "replay_refused_locally",
    src/superclaude/cli/issue_watch/launch.py:554:    refusal, ``unknown``/``replay_refused_locally`` with no id; and an exit-0 reply
    src/superclaude/cli/issue_watch/launch.py:565:            return LaunchOutcome("unknown", None, "replay_refused_locally")
    tests/issue_watch/test_launch.py:1423:    assert {"operation_id_mismatch", "replay_refused_locally"} <= launch.LAUNCH_DETAILS
    tests/issue_watch/test_launch.py:1425:    LaunchOutcome("unknown", None, "replay_refused_locally")
    tests/issue_watch/test_launch.py:1485:    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
    tests/issue_watch/test_launch.py:1517:    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
    tests/issue_watch/test_launch.py:1519:    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
    tests/issue_watch/test_launch.py:1525:    assert got == LaunchOutcome("unknown", None, "replay_refused_locally")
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
