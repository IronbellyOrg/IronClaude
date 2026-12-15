bc1ce71ee83c10d85d0557f3dfc28a105f4eca17
Review one task for spec compliance.

Task brief: ## Task 12: Make the reference model of a resumed run read the recorded freeze

Depends on: Task 11

Covers review finding CR-02 (see ./source.md section 7 row CR-02; section 8 item 7).

`src/superclaude/pr_submit/fsm.py` is a pure core: it imports neither `run_log` nor `recovery`, the `RunConfig` docstring (near line 976) says it keeps the core pure and testable, `RunConfig.resume` (line 983) is an unused string, and `run_skill` reads no log. So the recorded freeze reaches the model as one new input. Add to `RunConfig` one field `recorded_frozen_head: bool = False`, which the caller (the skill's resume step, and the new tests) fills from `rebuild_state()["frozen_head"]`, and make `_effective_ordinal` and `_proposal` (lines 1023 to 1032, the only two reads of `config.frozen_head`) treat the run as frozen when `config.frozen_head` or `config.recorded_frozen_head` is true. Do not add a public clamp helper for the skill to call, and do not read a log inside `run_skill`.

In `tests/pr_submit/test_autonomy_gates.py` (next to `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies`) add tests first. They build `RunConfig` directly; they do not use the `_resume` helper of `tests/pr_submit/test_crash_recovery.py`, which drives `conflict_resume_plan` and not `run_skill`. Defect cases (they fail before the fix, because the field does not exist): a run with the default `monitor_ordinal` 3, no `frozen_head` and `recorded_frozen_head=True` ends in the proposed state with the frozen report and zero edits, pushes, replies, resolves, re-triggers and draft calls; a `RunConfig` built from the `rebuild_state()` of a log that records the freeze (using Task 11) behaves the same. Preservation cases (they pass before and after): a run with neither input behaves exactly as before (the level 3 path); the typed `frozen_head=True` still freezes a run whose recorded input is false. Save the before-run as `./artifacts/t12-before.log`.

Acceptance criteria (ids in source order):
T12.AC1: The defect cases fail before the change and pass after it; the preservation cases pass before and after it; both runs are saved under `./artifacts/`.
T12.AC2: `_effective_ordinal`'s dependents (`_run_fallback` and `run_skill` in `src/superclaude/pr_submit/fsm.py`) behave as before for a run that is not frozen: all of `tests/pr_submit/test_autonomy_gates.py`, `test_skill_parse.py` and `test_merge_guard.py` pass.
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
Start sha: bc1ce71ee83c10d85d0557f3dfc28a105f4eca17
Diff against the start snapshot: diff --git a/src/superclaude/pr_submit/fsm.py b/src/superclaude/pr_submit/fsm.py
index 75309e693..31dae1ced 100644
--- a/src/superclaude/pr_submit/fsm.py
+++ b/src/superclaude/pr_submit/fsm.py
@@ -1018,18 +1018,26 @@ class RunConfig:
     # `--frozen-head` (issue 1276): the requested ordinal is capped at 1 wherever it is
     # read (see `_effective_ordinal`) and the proposal is the frozen report.
     frozen_head: bool = False
+    # Issue 1388: the freeze a resumed run reads back. This core reads no log, so the
+    # caller fills it from `RunLog.rebuild_state()["frozen_head"]`; the run is frozen when
+    # this or `frozen_head` (typed this run) is true.
+    recorded_frozen_head: bool = False
+
+
+def _is_frozen(config: RunConfig) -> bool:
+    return config.frozen_head or config.recorded_frozen_head
 
 
 def _effective_ordinal(config: RunConfig) -> int:
     """The ordinal the gates compare: the requested one, capped when the head is frozen."""
-    if config.frozen_head:
+    if _is_frozen(config):
         return min(config.monitor_ordinal, FROZEN_HEAD_MAX_MONITOR)
     return config.monitor_ordinal
 
 
 def _proposal(config: RunConfig) -> str:
     """What the L1 ceiling reports: the fix prompt, or the frozen report."""
-    return FROZEN_HEAD_REPORT if config.frozen_head else PROPOSE_PROMPT
+    return FROZEN_HEAD_REPORT if _is_frozen(config) else PROPOSE_PROMPT
 
 
 def _run_fallback(result: SkillResult, config: RunConfig) -> None:
diff --git a/tests/pr_submit/test_autonomy_gates.py b/tests/pr_submit/test_autonomy_gates.py
index ae42343a4..3fcfd6115 100644
--- a/tests/pr_submit/test_autonomy_gates.py
+++ b/tests/pr_submit/test_autonomy_gates.py
@@ -18,7 +18,8 @@ from superclaude.pr_submit.fsm import (
     run_skill,
     transition,
 )
-from superclaude.pr_submit.models import Finding, MonitorState
+from superclaude.pr_submit.models import EventType, Finding, MonitorState
+from superclaude.pr_submit.run_log import RunLog
 
 
 def _verified(path="src/app.py", line=10, body="off-by-one", **kw) -> Finding:
@@ -289,3 +290,75 @@ def test_frozen_head_report_is_not_the_fix_prompt():
     # without the flag the level-1 proposal is unchanged
     plain = run_skill(RunConfig(monitor_ordinal=1, findings=[_verified()]))
     assert plain.proposal == PROPOSE_PROMPT
+
+
+# Issue 1388 (CR-02): a resumed run keeps the freeze. The pure core reads no log, so the recorded
+# value reaches it as one RunConfig input that the caller fills from `rebuild_state()["frozen_head"]`.
+@pytest.mark.autonomy
+def test_a_recorded_freeze_at_the_default_level_makes_zero_side_effect_calls():
+    seams = _seams()
+    result = run_skill(
+        RunConfig(recorded_frozen_head=True, findings=[_verified()], **seams)
+    )
+    assert {name: s.calls for name, s in seams.items()} == dict.fromkeys(seams, 0)
+    assert (result.push_count, result.applied_edits, result.reply_count) == (0, 0, 0)
+    assert result.state == MonitorState.PROPOSED
+    assert result.proposal == FROZEN_HEAD_REPORT
+
+
+@pytest.mark.autonomy
+def test_a_recorded_freeze_also_clamps_the_declined_fallback():
+    seams, review = _seams(), _Recorder()
+    result = run_skill(
+        RunConfig(
+            recorded_frozen_head=True,
+            review_state="declined",
+            fallback_findings=[_verified()],
+            invoke_auggie_review=review,
+            **seams,
+        )
+    )
+    assert review.calls == 1
+    assert {name: s.calls for name, s in seams.items()} == dict.fromkeys(seams, 0)
+    assert result.state == MonitorState.PROPOSED
+    assert result.proposal == FROZEN_HEAD_REPORT
+
+
+@pytest.mark.autonomy
+def test_a_config_built_from_the_rebuilt_log_state_of_a_frozen_run_is_frozen(tmp_path):
+    log = RunLog(77, tmp_path)
+    log.append(
+        {
+            "event_type": EventType.RUN_STARTED.value,
+            "run_id": "r1",
+            "frozen_head": True,
+        }
+    )
+    seams = _seams()
+    result = run_skill(
+        RunConfig(
+            recorded_frozen_head=log.rebuild_state()["frozen_head"],
+            findings=[_verified()],
+            **seams,
+        )
+    )
+    assert {name: s.calls for name, s in seams.items()} == dict.fromkeys(seams, 0)
+    assert result.state == MonitorState.PROPOSED
+
+
+@pytest.mark.autonomy
+def test_a_run_with_neither_freeze_input_still_takes_the_level_3_path():
+    seams = _seams()
+    result = run_skill(RunConfig(monitor_ordinal=3, findings=[_verified()], **seams))
+    assert seams["apply_edits"].calls >= 1 and seams["do_push"].calls >= 1
+    assert result.proposal != FROZEN_HEAD_REPORT
+
+
+@pytest.mark.autonomy
+def test_the_typed_flag_still_freezes_a_run_whose_recorded_input_is_unset():
+    seams = _seams()
+    result = run_skill(
+        RunConfig(monitor_ordinal=3, frozen_head=True, findings=[_verified()], **seams)
+    )
+    assert {name: s.calls for name, s in seams.items()} == dict.fromkeys(seams, 0)
+    assert result.state == MonitorState.PROPOSED

--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t12-before.log
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.3.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.3.0
collected 15 items

tests/pr_submit/test_autonomy_gates.py ..........FFF..                   [100%]

=================================== FAILURES ===================================
E   TypeError: RunConfig.__init__() got an unexpected keyword argument 'recorded_frozen_head'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_autonomy_gates.py:301: TypeError: RunConfig.__init__() got an unexpected keyword argument 'recorded_frozen_head'
E   TypeError: RunConfig.__init__() got an unexpected keyword argument 'recorded_frozen_head'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_autonomy_gates.py:313: TypeError: RunConfig.__init__() got an unexpected keyword argument 'recorded_frozen_head'
E   TypeError: RunConfig.__init__() got an unexpected keyword argument 'recorded_frozen_head'
/home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names/tests/pr_submit/test_autonomy_gates.py:339: TypeError: RunConfig.__init__() got an unexpected keyword argument 'recorded_frozen_head'
=========================== short test summary info ============================
FAILED tests/pr_submit/test_autonomy_gates.py::test_a_recorded_freeze_at_the_default_level_makes_zero_side_effect_calls
FAILED tests/pr_submit/test_autonomy_gates.py::test_a_recorded_freeze_also_clamps_the_declined_fallback
FAILED tests/pr_submit/test_autonomy_gates.py::test_a_config_built_from_the_rebuilt_log_state_of_a_frozen_run_is_frozen
========================= 3 failed, 12 passed in 0.26s =========================


--- new file (full contents): .dev/tasks/to-do/TASK-WF-reviewRev1-20261215-083201/artifacts/t12-after.log
........................................................................ [ 98%]
............................................                             [100%]

================= 4111 passed, 26 skipped in 76.60s (0:01:16) ==================

Codegraph context
index_state: fresh
checked_at: 2026-12-15T08:37:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
projectPath: /home/coder/workspaces/worktrees/IronClaude/fix-frozen-head-and-branch-names
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep floor, confirmed by Read): _effective_ordinal is called by _run_fallback and run_skill in src/superclaude/pr_submit/fsm.py; _proposal by run_skill and the fallback; both now go through the new _is_frozen helper (config.frozen_head or config.recorded_frozen_head). The only reads of config.frozen_head in fsm.py are inside _is_frozen (SkillArgs.frozen_head and parse_args are the typed-flag side and unchanged). fsm.py imports neither run_log nor recovery. t12-after.log is the run of tests/pr_submit and tests/skills/test_worker_contract.py: 4111 passed, 26 skipped, which includes test_autonomy_gates.py, test_skill_parse.py and test_merge_guard.py.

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
