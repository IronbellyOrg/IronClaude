f90860841f2330e2ea4e8ee22040224f1e11a2d2
Review one task for spec compliance.

Task brief:
## Task 6: Test the quiet-flip wake and update the pinned change shapes

Depends on: Task 5

Update `tests/coord_watch/test_observation.py`: the exact-tuple pin of `FINGERPRINT_FIELDS` (the test `test_cleaned_is_not_a_fingerprint_field_and_a_row_without_it_is_valid`) gets `"progress"` appended; add parse tests (`quiet`, `advancing`, `unknown`, absent key, odd value) through `observe`, and `diff_fields` tests for a record with and without a `progress` key. Update `tests/coord_watch/test_changes.py`: the exact `new_row` dictionary asserted near lines 119 to 131 (`result.changes[0] == {...}` with the six keys) gets `"progress": "advancing"` in its `to` value, and every other exact `fields()` or `to` expectation in that file, in `tests/coord_watch/test_pending.py` and in `tests/coord_watch/test_module.py` that fails only because of the new key gets the same update (the executor finds them by running the folder). Then add the new tests to `tests/coord_watch/test_changes.py` using its `row`, `obs`, `seeded`, `run` and `at` helpers (the `row()` helper gets a `progress` keyword that defaults to `advancing`).

Covers: REQ-1599002

Acceptance criteria:
- T6.AC1: A seeded `working` row observed `quiet` creates a candidate and sends nothing on the first observation, sends exactly one `class_changed` change (its `from` is `{"progress": "advancing"}` and its `to` is `{"progress": "quiet"}`) on an observation at least `HYSTERESIS_S` later, and, once the test has stored the wake result's `snapshot` as the baseline (a `DetectorState` built from it, as the pending-slot code does on an accepted send, because `Detection.state()` keeps the old baseline until then; R3:F2), sends nothing on a third observation with the value unchanged (the quiet-flip wake test).
- T6.AC2: A row that returns to `advancing` before confirmation sends nothing (revert), and one that returns after the wake (fed to the same stored-snapshot baseline; R3:F2) sends one `class_changed` back to `advancing` and nothing more while the value is unchanged.
- T6.AC3: A baseline record written without a `progress` key (built by deleting the key from a `fold` record) against an `advancing` row sends nothing.
- T6.AC4: The existing new-row test near `test_changes.py` line 119 passes with `"progress": "advancing"` in the expected `to` value.
- T6.AC5: The new tests fail when `"progress"` is removed from `FINGERPRINT_FIELDS` and pass with it (recorded once in `./artifacts/t6-fails-without.md`); the whole of `tests/coord_watch/` passes.

Global constraints:

- Owner answers (quoted in `./source.md`): D1-a (progress value plus the existing change wake), D2-a (a refusing gate plus one sentence in WC-10), D3 read as drop. No repository text holds the coordinator's own timed sweep (it lives in the coordinator's session and memory notes), so D3 removes no repository text: `### WC-16. Coordinator loop` in `src/superclaude/core/WORKER-CONTRACT.md` already says no session schedules the pass, and it stays word for word (`tests/skills/test_worker_contract.py` pins it). The coordinator drops its own timed sweep only after a quiet wake has reached it in a live run; the executor reports that sentence in its completion message to the coordinator (never in the three-line result file) and does nothing else about it.
- Dependency on issue 1614 (the sweep row-reader fix, open, its worktree is at the same commit as this branch and has no pull request). Do not edit `src/superclaude/cli/sweep/probes.py` or `src/superclaude/cli/sweep/ledger.py`. Tasks 1 to 10 build and test the progress value from synthetic sweep input and do not need 1614. The live end-to-end check in Task 2 needs it: when the branch lacks the 1614 fix, that check is recorded as `not run` and the executor tells the coordinator, who decides whether to merge `origin/integration` again; the pull request body then uses the weaker issue line.
- Allowed files (from the source): `src/superclaude/cli/sweep/{classify,models,report}.py`, `src/superclaude/cli/coord_watch/observation.py`, one new script under `src/superclaude/hooks/scripts/`, `src/superclaude/hooks/hooks.json`, `src/superclaude/cli/install_hooks.py`, `src/superclaude/core/WORKER-CONTRACT.md`, and their tests under `tests/sweep/`, `tests/coord_watch/`, `tests/hooks/`. One line outside that list is needed: the script-name list in `tests/cli/test_install_hooks.py` (the installer test fixture writes one fake source per script name, and a name with no source is reported as a failed copy). The source says to stop and ask the owner when a diff would leave the allowed files, so Task 8 makes that one-line edit only when the plan approval the executor received names that file; without that, the executor stops at Task 8 and ends its message with a `DECISION NEEDED:` line that names the file and the reason. `src/superclaude/cli/sweep/contract.py` is not edited: the watcher reads the new path without it being in `WATCH_CONSUMED_FIELDS`, the way issue 1443 did for `lifecycle`, because a quiet publication tick still hands the watcher the fresh scan (`quiet_step` in `src/superclaude/cli/sweep/module.py`). The coordinator-protocol skill files `refs/wake.md` and `refs/watch.md` are scaffolding placeholders owned by a later child of issue 716 and are not edited; the coordinator procedure goes into WORKER-CONTRACT.md, where the liveness rules already live. Keep the whole diff under 900 changed lines.
- Not delivered by this plan: the concise-shape worker-list fixture and its tie test (the criterion for tests names them) belong to the row-reader fix of issue 1614, which owns `tests/sweep/fixtures/`. Unless that fix and its fixture are on the branch when the pull request is made, the pull request names issue 1599 with the weaker `Refs` line, never `Fixes`.
- Known limit, kept on purpose: a row that is first seen already quiet (a first seed, a restart, or a row that joins the baseline while quiet) is adopted silently by the existing seed and join rules of `changes.py`; only a change after the row is in the baseline sends a wake. A worker that is first seen as `could not determine` is still announced once after the existing 10-minute hold.
- A progress value of `quiet` is a request to inspect. It never changes a row's class, rule, class counts or `waiting_kind`, and the statement that a stalled worker is proved only by Orca stays as it is.
- Existing tests pin exact shapes that the new key and the new registration change. Besides the tests named in the tasks, the executor runs the whole of `tests/sweep/`, `tests/coord_watch/` and `tests/hooks/` after each code task and updates every expectation that fails only because of `progress` or the new Bash registration, in those folders.
- The launch-level guard of a claimed session may refuse an edit under `src/superclaude/hooks/`. If it does, stop that task, report it as blocked with the refused path, and never work around the guard.
- Never stage anything under `.claude/`; `make sync-dev` writes its copies there and they stay unstaged.

Start sha: f90860841f2330e2ea4e8ee22040224f1e11a2d2
Diff against the start snapshot:
diff --git a/tests/coord_watch/test_changes.py b/tests/coord_watch/test_changes.py
index f2268589e..fdc77518d 100644
--- a/tests/coord_watch/test_changes.py
+++ b/tests/coord_watch/test_changes.py
@@ -41,7 +41,16 @@ def at(seconds: int) -> str:
     return (T0 + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%SZ")
 
 
-def row(row_id, *, cls="working", kind=None, rule="running", unread=False, result=None):
+def row(
+    row_id,
+    *,
+    cls="working",
+    kind=None,
+    rule="running",
+    unread=False,
+    result=None,
+    progress="advancing",
+):
     return Row(
         row_id=row_id,
         class_name=cls,
@@ -52,6 +61,7 @@ def row(row_id, *, cls="working", kind=None, rule="running", unread=False, resul
         result=result,
         notes=(),
         unread=unread,
+        progress=progress,
     )
 
 
@@ -127,6 +137,7 @@ def test_a_new_row_that_is_a_decision_is_only_a_new_row_check_p():
             "policy": None,
             "person_started": False,
             "result": None,
+            "progress": "advancing",
         },
     }
     assert result.snapshot["orca:d2"]["waiting_kind"] == "a"
@@ -208,6 +219,93 @@ def test_a_result_only_difference_is_a_result_changed():
     assert kinds(result) == [("result_changed", "orca:d1")]
 
 
+# --- a worker that goes quiet (issue 1599) -------------------------------------------------------
+
+
+def adopted(result) -> DetectorState:
+    """The state after an accepted send: the baseline becomes the detection's snapshot."""
+    return DetectorState(baseline=result.snapshot, seeded=True)
+
+
+def test_a_row_that_goes_quiet_sends_one_wake_and_then_nothing_while_it_stays_quiet():
+    state = seeded(row("orca:d1"))
+
+    first = detect(obs(300, row("orca:d1", progress="quiet")), state, at(300))
+    assert first.quiet  # the first observation only creates a candidate
+    cand = first.candidates["diff:orca:d1"]
+    assert (cand["kind"], cand["from"], cand["to"]) == (
+        "class_changed",
+        {"progress": "advancing"},
+        {"progress": "quiet"},
+    )
+
+    woke = detect(
+        obs(300 + HYSTERESIS_S, row("orca:d1", progress="quiet")),
+        first.state(),
+        at(300 + HYSTERESIS_S),
+    )
+    assert kinds(woke) == [("class_changed", "orca:d1")]
+    assert woke.changes[0]["from"] == {"progress": "advancing"}
+    assert woke.changes[0]["to"] == {"progress": "quiet"}
+
+    # Detection.state() keeps the old baseline; only an accepted send adopts the snapshot
+    third = detect(
+        obs(300 + 2 * HYSTERESIS_S, row("orca:d1", progress="quiet")),
+        adopted(woke),
+        at(300 + 2 * HYSTERESIS_S),
+    )
+    assert not third.changes and not third.candidates
+
+
+def test_a_row_that_returns_to_advancing_before_confirmation_sends_nothing():
+    state = seeded(row("orca:d1"))
+
+    result = run(
+        state,
+        obs(300, row("orca:d1", progress="quiet")),
+        obs(360, row("orca:d1")),
+        obs(360 + HYSTERESIS_S, row("orca:d1")),
+    )
+
+    assert not result.changes and not result.candidates
+
+
+def test_a_row_that_returns_to_advancing_after_the_wake_sends_one_change_back():
+    state = seeded(row("orca:d1", progress="quiet"))
+
+    back = run(
+        state,
+        obs(300, row("orca:d1")),
+        obs(300 + HYSTERESIS_S, row("orca:d1")),
+    )
+    assert kinds(back) == [("class_changed", "orca:d1")]
+    assert back.changes[0]["from"] == {"progress": "quiet"}
+    assert back.changes[0]["to"] == {"progress": "advancing"}
+
+    after = detect(
+        obs(300 + 2 * HYSTERESIS_S, row("orca:d1")),
+        adopted(back),
+        at(300 + 2 * HYSTERESIS_S),
+    )
+    assert not after.changes and not after.candidates
+
+
+def test_a_baseline_written_without_progress_sends_nothing_for_an_advancing_row():
+    record = fold(None, row("orca:d1"), at(0))
+    del record["progress"]  # a baseline file written before issue 1599
+    state = DetectorState(
+        baseline={"orca:d1": {**record, "entered_in_ask": False}}, seeded=True
+    )
+
+    result = run(
+        state,
+        obs(300, row("orca:d1")),
+        obs(300 + HYSTERESIS_S, row("orca:d1")),
+    )
+
+    assert not result.changes and not result.candidates
+
+
 def test_hysteresis_floor_one_second_short_reports_nothing_and_the_floor_itself_reports():
     state = seeded(row("orca:d1"))
     first = obs(300, row("orca:d1", cls="idle"))
diff --git a/tests/coord_watch/test_observation.py b/tests/coord_watch/test_observation.py
index b468b6300..110ae3d6b 100644
--- a/tests/coord_watch/test_observation.py
+++ b/tests/coord_watch/test_observation.py
@@ -53,11 +53,14 @@ def row(
     notes=(),
     result=None,
     lifecycle=None,
+    progress=None,
     **kw,
 ):
     dims = {"result": result}
     if lifecycle is not None:  # None leaves the key out: a payload with no lifecycle
         dims["lifecycle"] = lifecycle
+    if progress is not None:  # None leaves the key out: a payload with no progress
+        dims["progress"] = progress
     return {
         "row_id": row_id,
         "class": cls,
@@ -883,6 +886,45 @@ def test_cleaned_is_not_a_fingerprint_field_and_a_row_without_it_is_valid():
     assert built().cleaned is False  # a Row built without it, as the other tests do
 
 
+# --- progress (issue 1599): only an exact "quiet" differs from the old behaviour -------------------
+
+
+@pytest.mark.parametrize(
+    ("given", "read"),
+    [
+        ("quiet", "quiet"),
+        ("advancing", "advancing"),
+        ("unknown", "advancing"),
+        (None, "advancing"),  # the key is left out of the payload
+        (7, "advancing"),
+        ("", "advancing"),
+        ("QUIET", "advancing"),
+    ],
+)
+def test_only_an_exact_quiet_progress_is_read_as_quiet(tmp_path, given, read):
+    obs = observe(payload(tmp_path, rows=[row("orca:d1", progress=given)]), tmp_path)
+
+    assert isinstance(
+        obs, Observation
+    )  # an odd or missing value never makes the payload unusable
+    assert obs.rows["orca:d1"].progress == read
+
+
+def test_diff_fields_reads_a_record_without_progress_as_advancing():
+    record = fold(None, built(), T0)
+    del record["progress"]  # a baseline file written before issue 1599
+
+    assert diff_fields(record, built()) == []
+    assert diff_fields(record, built(progress="quiet")) == ["progress"]
+
+
+def test_a_progress_only_difference_is_the_one_changed_field():
+    record = fold(None, built(progress="quiet"), T0)
+
+    assert diff_fields(record, built(progress="advancing")) == ["progress"]
+    assert diff_fields(record, built(progress="quiet")) == []
+
+
 @pytest.mark.parametrize(
     ("case", "cleaned"),
     [
Codegraph context
index_state: fresh; checked_at: 2026-12-22T18:49:40Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1599; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1599
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b, Grep and Read floor): tests/coord_watch/test_pending.py and tests/coord_watch/test_module.py were not edited because no test in them failed from the new key (the whole of tests/coord_watch passes: 398 passed). The evidence file for the fails-without check is /home/coder/workspaces/worktrees/IronClaude/issue-1599/.dev/tasks/to-do/TASK-WF-issue1599WithThe-20261222-184246/artifacts/t6-fails-without.md (4 failed without the FINGERPRINT_FIELDS entry, 18 passed with it; the pin test of the tuple, deselected by that -k filter, also fails without it). Source file src/superclaude/cli/coord_watch/observation.py was completed in Task 5 and is not part of this task's diff. In test_changes.py, Detection.state() keeps the old baseline until a send is accepted, so the helper adopted() builds DetectorState(baseline=result.snapshot, seeded=True), as the pending-slot code does.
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
