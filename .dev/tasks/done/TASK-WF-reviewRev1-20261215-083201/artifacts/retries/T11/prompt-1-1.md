0cf4e835aa8dbbba49712e244ae64a3c3639cd49
Review one task for spec compliance.

Task brief: ## Task 11: Fold the freeze out of the run log, one way

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7; the choice to record the freeze is listed under Constraints).

In `src/superclaude/pr_submit/run_log.py` make `RunLog.rebuild_state` return a new key `frozen_head` (default `False`) that becomes `True` when any event of type `run_started` carries `frozen_head: true`, and never goes back to `False` (the same one-way pattern as the `effective_max_rounds` clamp fold, the `MAX_ROUNDS_CLAMPED` branch). Add no event type: `len(EventType)` stays 45 (the pin is in `tests/pr_submit/test_codex_reviews.py`), and `run_started` already exists as `EventType.RUN_STARTED` in `src/superclaude/pr_submit/models.py`. `RunLog.append` validates only the event type and redacts, so an extra field on `run_started` is written and read back.

Name `frozen_head` among the defaults in the legacy-log sentence of the `rebuild_state` docstring (`run_log.py` lines 214 to 217).

The new key breaks an exact pin that this task must edit. In `tests/pr_submit/test_run_log.py` the dict `_NEW_KEY_DEFAULTS` (lines 350 to 356) lists the keys a legacy log rebuilds, and `test_fold_old_log_without_kind_rebuilds_identically` asserts the exact key set and whole-dict equality (lines 442 to 443; its docstring at lines 438 to 439 says no other key is added). Add `"frozen_head": False` to `_NEW_KEY_DEFAULTS` and reword that docstring so it says a legacy log also rebuilds `frozen_head` as `False`. These are the only edits to an existing test of that file.

Add new tests first in `tests/pr_submit/test_run_log.py`. Defect cases (they fail before the fix): a log with no `run_started` gives `frozen_head` `False` (the key is missing today); a `run_started` with `frozen_head: true` gives `True`; a later `run_started` without the field after one with it keeps `True`. Preservation cases (they pass before and after): a log written by `append` with the field reads back the same field through `read_events`; every key that existed before is rebuilt exactly as before. Save the before-run as `./artifacts/t11-before.log`.

Acceptance criteria (ids in source order):
T11.AC1: The defect cases fail before the change and pass after it; the two preservation cases pass before and after; both runs are saved under `./artifacts/`.
T11.AC2: The 50 callers of `rebuild_state` keep working: all of `tests/pr_submit/test_run_log.py` (with the one pin edit above), `test_crash_recovery.py`, `test_idempotency.py`, `test_conflict_e2e.py`, `test_codex_reviews.py`, `test_merge_guard_scenarios.py` and `test_edge_cases.py` pass, and the callers in `src/superclaude/pr_submit/recovery.py` (`resume` and `resolve_crash_window_plan`) are unchanged.
Global constraints: ## Constraints
- Add no size, line-count or file-count limit anywhere: no new test, constant or sentence that caps a skill, command, reference, plan or diff. Existing assertions and guidance of that kind are for issue 1379 and pull request 1381 to remove or keep; this plan edits none of them and does not remove the developer guide's real size guidance (group C of the review's section 6). Judge the pr-submit skill against the practice of the eight top skills (issue, brainstorm, workflow, implement, pr-submit, post-release, troubleshoot, reflect) and the developer guide checklist, not against figures.
- Edit installed primitives only under `src/superclaude/`, then run `make sync-dev` and confirm with `make verify-sync`. Stage no path of the project's `.claude` mirror except `.claude/settings.json`. Do not edit `CLAUDE.md` (guard tests tied to issue 769 refuse it); any patch it needs goes under `./artifacts/` and is listed in the pull request body as waiting for the issue 769 owner.
- Use `uv run` for every Python and test command. Use no `rm` command: scratch folders come from `mktemp -d` and stay; a test may remove its own temporary files with Python code inside `tmp_path`.
- Shared files (`tests/skills/test_worker_contract.py`, `src/superclaude/core/HOW-WE-WORK.md`, `CHANGELOG.md`, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`) are edited by other workers at the same time: keep every addition on a conflict and merge `origin/integration` before each push.
- Phases 1, 2 and 5 touch the runbook, the parity script, their tests and the disposition records. Phases 3 and 4 touch the pr-submit skill, command, references, user guides and `tests/pr_submit`. The two groups share no file, so they may go out as separate pull requests, each cut from `origin/integration` and never stacked on another pull request's branch, each opened through `/sc:pr-submit --monitor 3`. Nothing is merged. The only writes to GitHub that the tasks make themselves are the one issue filed in Task 14 and the one comment posted in Task 15; every other GitHub write goes through the pull requests.
- Create nothing on GitHub for OI-1: the staging branch, its ruleset, the hook install, the vendor bot settings and the parity run are owner-run admin work and stay OWNER-GATED. Issue 1268 stays open and no text says staging is ready.
- Owner choices taken without asking, on the authority of the launch prompt of issue 1388 and rule 4 of the brief (take the review's recommendation, or the safer option, and record it with what flipping it would change): they are recorded under "Answered by the builder" in `.dev/issues/1388/progress.md`. CR-02 records the freeze by reusing the existing `run_started` event (a lost flag fails open to level 3, so recording is the safer option); CR-03 gives the fallback review the level `L1+` and a frozen run passes `--no-remediation-offer`; CR-04 appends one clause to the Wave 4 bullet and leaves the plan gate line and its registry key alone; CR-05 rejects an empty reference instead of picking another merged pull request; CR-09 adds the pattern test and leaves the three loaders as they are.
- Tests are split by what they guard. A defect case guards a behaviour that is wrong today: it fails before the change and passes after it. A preservation case guards a behaviour that already works and must keep working: it passes before and after the change. Each task that adds tests names its preservation cases in its acceptance criteria and saves the run taken before the fix as `./artifacts/t<N>-before.log` (N is the task number; the log shows the defect cases failing and the preservation cases passing); the fix saves the passing run as `./artifacts/t<N>-after.log`. A task whose tests are all preservation cases says so and gives its own proof that the tests can fail.
- The final whole-plan checks belong to the executor: the full repository suite, lint (`make lint`), the format check and `make verify-sync`, with the actual command output saved under `./artifacts/`. They also include a search of `./artifacts/` and of the pull request body text written at the pull request step, which must find no sentence that calls the reference-model tests a live run (P1).
Start sha: 0cf4e835aa8dbbba49712e244ae64a3c3639cd49
Diff against the start snapshot: diff --git a/src/superclaude/pr_submit/run_log.py b/src/superclaude/pr_submit/run_log.py
index e24260c15..5a044682c 100644
--- a/src/superclaude/pr_submit/run_log.py
+++ b/src/superclaude/pr_submit/run_log.py
@@ -211,10 +211,16 @@ class RunLog:
           ``release_cause``, ``run_owned``, ``redraft_pending``, ``ready_calls``,
           ``progress_since_ready``, ``expected_head``).
 
-        A log without ``kind`` fields, conflict-cycle events or guard events
-        rebuilds every pre-existing key exactly as before, with the four #305 keys
-        at their defaults (``0``, ``[]``, ``None``, ``False``) and ``draft_guard``
-        ``None`` (NFR-12).
+        Issue 1388 (CR-02) adds one key:
+
+        - ``frozen_head``: ``True`` once any ``run_started`` event carries
+          ``frozen_head: true``; it never goes back to ``False`` (one-way, like the
+          max-rounds clamp). A resumed run reads it so a frozen run stays frozen.
+
+        A log without ``kind`` fields, conflict-cycle events, guard events or a
+        frozen ``run_started`` rebuilds every pre-existing key exactly as before, with
+        the four #305 keys at their defaults (``0``, ``[]``, ``None``, ``False``),
+        ``draft_guard`` ``None`` and ``frozen_head`` ``False`` (NFR-12).
         """
         state = {
             "pr_number": self.pr_number,
@@ -237,6 +243,8 @@ class RunLog:
             "push_rejected": False,
             # Issue #375: the folded merge-guard record (None until a guard event).
             "draft_guard": None,
+            # Issue 1388: the freeze recorded on `run_started` (one-way, False until set).
+            "frozen_head": False,
         }
         sets = {s: set() for s in IDEMPOTENCY_SETS}
         retriggered_cycles: set = set()
@@ -291,6 +299,9 @@ class RunLog:
                 state["effective_max_rounds"] = (
                     clamp if prev is None else min(prev, clamp)
                 )
+            elif et == EventType.RUN_STARTED.value and ev.get("frozen_head") is True:
+                # One-way fold: a later `run_started` without the field never un-freezes.
+                state["frozen_head"] = True
             elif et == EventType.SYNC_STARTED.value:
                 cycle_id = _cycle_key(ev)
                 if cycle_id is not None:
diff --git a/tests/pr_submit/test_run_log.py b/tests/pr_submit/test_run_log.py
index cc5ad8d98..85627916f 100644
--- a/tests/pr_submit/test_run_log.py
+++ b/tests/pr_submit/test_run_log.py
@@ -353,6 +353,7 @@ _NEW_KEY_DEFAULTS = {
     "open_conflict_cycle": None,
     "push_rejected": False,
     "draft_guard": None,
+    "frozen_head": False,
 }
 
 
@@ -436,7 +437,7 @@ def _sync_concluded(rl: RunLog, cycle_id: str, outcome: str = "pushed", **extra)
 
 def test_fold_old_log_without_kind_rebuilds_identically(tmp_path):
     """NFR-12: a recorded legacy log rebuilds every pre-existing key unchanged and
-    the new keys at their defaults; no other key is added."""
+    the new keys at their defaults (`frozen_head` False among them); no other key is added."""
     state = _legacy_runlog(tmp_path).rebuild_state()
     assert {k: state[k] for k in _LEGACY_EXPECTED} == _LEGACY_EXPECTED
     assert set(state) == set(_LEGACY_EXPECTED) | set(_NEW_KEY_DEFAULTS)
@@ -450,6 +451,46 @@ def test_legacy_log_rebuilds_with_draft_guard_none(tmp_path):
     assert {k: state[k] for k in _LEGACY_EXPECTED} == _LEGACY_EXPECTED
 
 
+def _run_started(rl: RunLog, **extra) -> None:
+    rl.append({"event_type": EventType.RUN_STARTED.value, "run_id": "r1", **extra})
+
+
+def test_frozen_head_is_false_without_a_run_started(tmp_path):
+    """Issue 1388 (CR-02): a log with no `run_started` rebuilds `frozen_head` False."""
+    assert RunLog(77, tmp_path).rebuild_state()["frozen_head"] is False
+
+
+def test_a_run_started_with_frozen_head_true_rebuilds_true(tmp_path):
+    rl = RunLog(77, tmp_path)
+    _run_started(rl, frozen_head=True)
+    assert rl.rebuild_state()["frozen_head"] is True
+
+
+def test_a_later_run_started_without_the_field_keeps_frozen_head_true(tmp_path):
+    """One-way, like the max-rounds clamp: nothing un-freezes a run."""
+    rl = RunLog(77, tmp_path)
+    _run_started(rl, frozen_head=True)
+    _run_started(rl)
+    _run_started(rl, frozen_head=False)
+    assert rl.rebuild_state()["frozen_head"] is True
+
+
+def test_the_frozen_head_field_of_run_started_is_read_back_from_the_log(tmp_path):
+    rl = RunLog(77, tmp_path)
+    _run_started(rl, frozen_head=True)
+    event = next(
+        e for e in rl.read_events() if e["event_type"] == EventType.RUN_STARTED.value
+    )
+    assert event["frozen_head"] is True
+
+
+def test_every_key_that_existed_before_the_freeze_is_rebuilt_as_before(tmp_path):
+    state = _legacy_runlog(tmp_path).rebuild_state()
+    assert {k: state[k] for k in _LEGACY_EXPECTED} == _LEGACY_EXPECTED
+    earlier = {k: v for k, v in _NEW_KEY_DEFAULTS.items() if k != "frozen_head"}
+    assert {k: state[k] for k in earlier} == earlier
+
+
 def _guard_requested(rl: RunLog, to: str, **extra) -> None:
     rl.append(
         {

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t11-before.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 40 items

tests/pr_submit/test_run_log.py ................FFF..................... [100%]

=================================== FAILURES ===================================
E   KeyError: 'frozen_head'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_run_log.py:459: KeyError: 'frozen_head'
E   KeyError: 'frozen_head'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_run_log.py:465: KeyError: 'frozen_head'
E   KeyError: 'frozen_head'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_run_log.py:474: KeyError: 'frozen_head'
=========================== short test summary info ============================
FAILED tests/pr_submit/test_run_log.py::test_frozen_head_is_false_without_a_run_started
FAILED tests/pr_submit/test_run_log.py::test_a_run_started_with_frozen_head_true_rebuilds_true
FAILED tests/pr_submit/test_run_log.py::test_a_later_run_started_without_the_field_keeps_frozen_head_true
========================= 3 failed, 37 passed in 7.26s =========================


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t11-after.log
........................................................................ [ 98%]
............................................                             [100%]

================= 4106 passed, 26 skipped in 74.70s (0:01:14) ==================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor, confirmed by Read): RunLog.rebuild_state has callers in source at src/superclaude/pr_submit/recovery.py (resume, resolve_crash_window_plan; unchanged by this task, see git diff stat) and in tests under tests/pr_submit (test_run_log.py, test_crash_recovery.py, test_idempotency.py, test_conflict_e2e.py, test_codex_reviews.py, test_merge_guard_scenarios.py, test_edge_cases.py). The new key frozen_head is additive; the only existing test whose whole-dict pin changed is test_fold_old_log_without_kind_rebuilds_identically (its _NEW_KEY_DEFAULTS gained frozen_head False). len(EventType) is unchanged: EventType.RUN_STARTED already existed (src/superclaude/pr_submit/models.py). t11-after.log is the run of tests/pr_submit and tests/skills/test_worker_contract.py: 4106 passed, 26 skipped.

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
