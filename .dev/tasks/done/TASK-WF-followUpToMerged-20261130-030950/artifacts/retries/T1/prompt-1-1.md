0610f3af0082531708df4446372261c99e0973be
Review one task for spec compliance.

Task brief: ## Task 1: Count a claim marker stamped in the same second as the re-arm

In `src/superclaude/cli/issue_watch/cycle.py`, `Watcher._hit` takes the optional `rearmed_at` argument and keeps a marker only when `predicates.marker_time(m) > rearmed_at`. The re-arm time is stored in whole seconds (`record.rearm`, `StoreDoc.rearmed`) and GitHub stamps comments in whole seconds, so a genuine marker created in the same second as the re-arm compares equal and is rejected. Change that comparison to `>=` and say why in the docstring: an earlier run's marker cannot share the second of a re-arm, because a `claimed` entry needs an earlier cycle to have seen that marker. Only the `rearmed_at` comparison changes; the `approved_at` strict `>` of `predicates.marker_in_window` and every other caller (`_reclaim`, the first-claim check in `_examine`) stay as they are.

In `tests/issue_watch/test_cycle.py`, in the Implement block that holds `test_an_earlier_runs_claim_marker_does_not_confirm_a_rearmed_launch__pr944` and `test_a_marker_after_the_rearm_still_confirms_the_launch__pr944`, add a test that a marker whose time equals `rearmed[9]` to the second confirms a `launched` entry (decision `claimed`), keep the one-second-before case as not confirming, keep the after case as confirming, and rename any test whose name asserts the strict form.

Acceptance criteria:
- `Watcher._hit` in `src/superclaude/cli/issue_watch/cycle.py` compares `predicates.marker_time(m) >= rearmed_at`, and its docstring states the whole-second reason.
- A marker created in the same second as the re-arm confirms a `launched` entry; a marker one second before the re-arm does not; a marker after it does; the three cases are separate tests in `tests/issue_watch/test_cycle.py`, and the existing before-the-skew case still ends `already_dispatched`.
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes, and the same-second test fails when the comparison is put back to `>`.

AC ids:
T1.AC1: `Watcher._hit` in `src/superclaude/cli/issue_watch/cycle.py` compares `predicates.marker_time(m) >= rearmed_at`, and its docstring states the whole-second reason.
T1.AC2: A marker created in the same second as the re-arm confirms a `launched` entry; a marker one second before the re-arm does not; a marker after it does; the three cases are separate tests in `tests/issue_watch/test_cycle.py`, and the existing before-the-skew case still ends `already_dispatched`.
T1.AC3: `uv run pytest tests/issue_watch/test_cycle.py -q` passes, and the same-second test fails when the comparison is put back to `>`.
Global constraints: ## Constraints

- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Scope of the actor rule is the re-arm path of `cycle._rearm` only: a first claim at Implement and the other four Statuses (Research, Spec, Plan, Debug) keep their current behaviour, and the design note states that limit.
- The approval, assignment, label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`), the ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py`, the advance-marker rule (`predicates.advance_marker_newer`, `implement_coordinator_move`), the `_launch` ordering, the day cap and the origin check are not changed.
- The watcher and the coordinator share one `gh` login, so the coordinator's own moves are told apart by the advance marker, never by the actor of the Status change.
- The new GraphQL read is read only: the query holds no mutation, takes the repository as the two variables `$owner` and `$name`, and `tests/issue_watch/test_security_invariants.py` still shows `complete.py` and `repo_init.py` as the only GitHub writers.
- Automated checks use fake `gh` and Orca runners (the `gh_world` fixture of `tests/issue_watch/conftest.py`); no live issue or Project is touched.
- Focused suites that must pass: `tests/issue_watch`, `tests/issue_pipeline`, `tests/skills/test_worker_contract.py` and `tests/commands/test_issue_command.py`; `make lint` and `make verify-sync` pass.
Start sha: 0610f3af0082531708df4446372261c99e0973be
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_watch/cycle.py b/src/superclaude/cli/issue_watch/cycle.py
index fa99da26b..d48688db7 100644
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -920,7 +920,12 @@ class _Cycle:
 
         ``rearmed_at`` (issue 891) is the re-arm time of the issue: the five-minute
         skew of the pending window must not admit a marker an earlier run posted
-        before the re-arm, so only a marker strictly after it can confirm.
+        before the re-arm, so only a marker at or after it can confirm. The
+        comparison is ``>=`` because the store keeps the re-arm time in whole
+        seconds and GitHub stamps comments in whole seconds: a genuine marker
+        created in the same second as the re-arm compares equal. An earlier run's
+        marker cannot share that second, because a ``claimed`` entry needs an
+        earlier cycle to have seen the marker before the re-arm could happen.
         """
         if pending_at is None and approved_at is None:
             return False
@@ -931,7 +936,7 @@ class _Cycle:
                 pending_at=pending_at,
                 approved_at=approved_at,
             )
-            and (rearmed_at is None or predicates.marker_time(m) > rearmed_at)
+            and (rearmed_at is None or predicates.marker_time(m) >= rearmed_at)
             for m in markers  # type: ignore[attr-defined]
         )
 
diff --git a/tests/issue_watch/test_cycle.py b/tests/issue_watch/test_cycle.py
index 2fd0ab0aa..7f0206c95 100644
--- a/tests/issue_watch/test_cycle.py
+++ b/tests/issue_watch/test_cycle.py
@@ -5816,6 +5816,34 @@ def test_a_marker_after_the_rearm_still_confirms_the_launch__pr944(
     assert _entry(tmp_state, 9).state == "claimed"
 
 
+def test_a_marker_in_the_same_second_as_the_rearm_confirms_the_launch__pr944_followup(
+    tmp_path, tmp_state, gh_world
+):
+    """The re-arm time and GitHub's stamp are both whole seconds: equal counts."""
+    pending = CYCLE_NOW - timedelta(minutes=1)
+    rearmed = pending - timedelta(seconds=10)
+    world = _world(gh_world, markers=[_mark(rearmed)])  # same second as the re-arm
+    _seed(tmp_state, 9, "launched", pending)
+    _seed_doc(tmp_state, rearmed={9: rearmed})
+    res, _ = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "claimed")]
+    assert _entry(tmp_state, 9).state == "claimed"
+
+
+def test_a_marker_one_second_before_the_rearm_does_not_confirm_the_launch__pr944_followup(
+    tmp_path, tmp_state, gh_world
+):
+    pending = CYCLE_NOW - timedelta(minutes=1)
+    rearmed = pending - timedelta(seconds=10)
+    world = _world(gh_world, markers=[_mark(rearmed - timedelta(seconds=1))])
+    _seed(tmp_state, 9, "launched", pending)
+    _seed_doc(tmp_state, rearmed={9: rearmed})
+    res, deps = _run(tmp_path, tmp_state, world)
+    assert _decisions(_lines_of(tmp_state, res)) == [(9, "already_dispatched")]
+    assert _entry(tmp_state, 9).state != "claimed"
+    assert deps.launcher.calls == []
+
+
 def test_a_launched_implement_keeps_implement_recorded(tmp_path, tmp_state, gh_world):
     world = _world(gh_world)
     _claimed_run(tmp_state)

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
