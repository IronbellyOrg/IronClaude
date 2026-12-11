3907110bce4aecdbb4d2e97019b0f1be3efbdc79
Review one task for spec compliance.

Task brief: 
## Task 2: Clamp the run configuration and print the frozen report instead of the fix prompt

Depends on: Task 1

Covers D19.2 (the end report), D19.3 and issue 1276 criteria 2 and 3. In `src/superclaude/pr_submit/fsm.py` add a constant `FROZEN_HEAD_REPORT` beside `PROPOSE_PROMPT` (line 49) that says the head is frozen, that nothing was edited, pushed or replied to, and that fixes belong in a separate pull request or a new promoted commit; it must not contain "y/n". Add `frozen_head: bool = False` to `RunConfig` (line 933). Compute the effective ordinal once, as `min(config.monitor_ordinal, 1)` when `frozen_head` is set, and use it at both places that read `config.monitor_ordinal`: `run_skill` (line 1128) and `_run_fallback` (line 1030), so a requested level 3 cannot edit or push through the fallback either. Set `result.proposal` to `FROZEN_HEAD_REPORT` instead of `PROPOSE_PROMPT` at both proposal sites (lines 1055 and 1192) when `frozen_head` is set. Leave `transition`, `evaluate_push_decision`, `models.py`, `run_log.py` and `merge_guard.py` unchanged. Add two tests to `tests/pr_submit/test_autonomy_gates.py`, using `_Recorder` and `_verified` already defined there: `test_frozen_head_requested_at_l3_never_edits_pushes_or_replies` and `test_frozen_head_report_is_not_the_fix_prompt`.

Acceptance criteria:
- T2.AC1: With `RunConfig(monitor_ordinal=3, frozen_head=True, findings=[_verified()])` and recorders on `apply_edits`, `do_push`, `do_reply`, `do_resolve` and `do_retrigger`, every recorder has zero calls, `result.push_count == 0`, `result.applied_edits == 0`, no fix commit is modelled and `result.state` is `MonitorState.PROPOSED`. `RunConfig` has no draft-toggle seam (read at lines 962-975), so the draft guard is covered by Task 3.
- T2.AC2: The same configuration with `review_state="declined"` and `fallback_findings=[_verified()]` still lets the `invoke_auggie_review` seam be called (the permitted fallback review, design D19.3), while the `apply_edits`, `do_push`, `do_reply` and `do_resolve` recorders stay at zero and `push_count` is 0. The test fails if `_run_fallback` keeps reading the unclamped `config.monitor_ordinal`.
- T2.AC3: With `frozen_head=True` the proposal is `FROZEN_HEAD_REPORT`, differs from `PROPOSE_PROMPT`, contains "frozen" and does not contain "y/n"; with `frozen_head` left off the proposal is still exactly "fix these? y/n" (existing `test_t402_l1_emits_exact_proposal` unchanged and green).
- T2.AC4: `uv run pytest tests/pr_submit/test_autonomy_gates.py -k frozen_head` passes, and the other 19 files that use `RunConfig` or `run_skill` under `tests/pr_submit/` (for example `test_auggie_fallback.py`, `test_loop_guard.py`, `test_silence.py`) still pass.
Global constraints: 
## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.
Start sha: 3907110bce4aecdbb4d2e97019b0f1be3efbdc79
Diff against the start snapshot: 
diff --git a/src/superclaude/pr_submit/fsm.py b/src/superclaude/pr_submit/fsm.py
index b63c22cdb..53202ef34 100644
--- a/src/superclaude/pr_submit/fsm.py
+++ b/src/superclaude/pr_submit/fsm.py
@@ -52,6 +52,13 @@ MAX_ROUNDS_ERROR = "--max-rounds hard cap is 6"
 # The exact L1 user-facing proposal prompt (FR-4.1 / T-402).
 PROPOSE_PROMPT = "fix these? y/n"
 
+# The end report of a `--frozen-head` run (issue 1276). It replaces the proposal above:
+# a frozen head is never edited, so there is nothing to approve here.
+FROZEN_HEAD_REPORT = (
+    "head is frozen: nothing was edited, committed, pushed or replied to; "
+    "fixes belong in a separate pull request or a new commit on the source branch"
+)
+
 
 # --------------------------------------------------------------------------- #
 # Argument parsing (spec FR-1.1 / FR-1.2 / FR-1.6 / FR-1.7)
@@ -984,6 +991,21 @@ class RunConfig:
     # I/O lives in SKILL.md — these stay recording-only seams (NFR-6 core purity).
     do_retrigger: Callable[..., None] = _noop
     invoke_auggie_review: Callable[..., None] = _noop
+    # `--frozen-head` (issue 1276): the requested ordinal is capped at 1 wherever it is
+    # read (see `_effective_ordinal`) and the proposal is the frozen report.
+    frozen_head: bool = False
+
+
+def _effective_ordinal(config: RunConfig) -> int:
+    """The ordinal the gates compare: the requested one, capped when the head is frozen."""
+    if config.frozen_head:
+        return min(config.monitor_ordinal, FROZEN_HEAD_MAX_MONITOR)
+    return config.monitor_ordinal
+
+
+def _proposal(config: RunConfig) -> str:
+    """What the L1 ceiling reports: the fix prompt, or the frozen report."""
+    return FROZEN_HEAD_REPORT if config.frozen_head else PROPOSE_PROMPT
 
 
 def _run_fallback(result: SkillResult, config: RunConfig) -> None:
@@ -1038,7 +1060,7 @@ def _run_fallback(result: SkillResult, config: RunConfig) -> None:
         result.state = MonitorState.HALT_MAX_ROUNDS
         return
 
-    ordinal = config.monitor_ordinal
+    ordinal = _effective_ordinal(config)
     fallback_findings = list(config.fallback_findings)
     result.findings = fallback_findings
 
@@ -1063,7 +1085,7 @@ def _run_fallback(result: SkillResult, config: RunConfig) -> None:
     if not gate_edit(ordinal):
         result.state = MonitorState.PROPOSED
         result.applied_edits = 0
-        result.proposal = PROPOSE_PROMPT
+        result.proposal = _proposal(config)
         return
 
     result.applied_edits = config.apply_edits(verified)
@@ -1136,7 +1158,7 @@ def run_skill(config: RunConfig | None = None, **overrides) -> SkillResult:
             setattr(config, k, v)
 
     result = SkillResult(state=MonitorState.S0_IDLE)
-    ordinal = config.monitor_ordinal
+    ordinal = _effective_ordinal(config)
 
     # G-arm: L0 returns immediately, byte-identical to today (AC-1).
     if not gate_arm(ordinal):
@@ -1200,7 +1222,7 @@ def run_skill(config: RunConfig | None = None, **overrides) -> SkillResult:
             # L1 ceiling: propose, apply NO edits. Emit the exact "fix these? y/n".
             result.state = MonitorState.PROPOSED
             result.applied_edits = 0
-            result.proposal = PROPOSE_PROMPT
+            result.proposal = _proposal(config)
             break
 
         # S3_FIXING: apply the diagnosed edits in the working tree.
diff --git a/tests/pr_submit/test_autonomy_gates.py b/tests/pr_submit/test_autonomy_gates.py
index 8d1364e84..ae42343a4 100644
--- a/tests/pr_submit/test_autonomy_gates.py
+++ b/tests/pr_submit/test_autonomy_gates.py
@@ -12,6 +12,7 @@ from __future__ import annotations
 import pytest
 
 from superclaude.pr_submit.fsm import (
+    FROZEN_HEAD_REPORT,
     PROPOSE_PROMPT,
     RunConfig,
     run_skill,
@@ -194,3 +195,97 @@ def test_transition_conflicting_edge():
         transition(ms.S2_CLASSIFY, "findings", {"monitor_ordinal": 3, **budget})
         == ms.S2B_VERIFY
     )
+
+
+_SIDE_EFFECT_SEAMS = (
+    "apply_edits",
+    "do_push",
+    "do_reply",
+    "do_resolve",
+    "do_retrigger",
+)
+
+
+class _EditRecorder(_Recorder):
+    """Counts calls and reports one applied edit, as the real edit step does."""
+
+    def __call__(self, *_a, **_k) -> int:
+        super().__call__()
+        return 1
+
+
+def _seams() -> dict[str, _Recorder]:
+    seams = {name: _Recorder() for name in _SIDE_EFFECT_SEAMS}
+    seams["apply_edits"] = _EditRecorder()
+    return seams
+
+
+@pytest.mark.autonomy
+@pytest.mark.p0
+def test_frozen_head_requested_at_l3_never_edits_pushes_or_replies():
+    """Issue 1276: `--frozen-head` with a requested level 3 makes zero edit, push,
+    reply, resolve and re-trigger calls, no fix commit, and push count 0. `RunConfig`
+    has no draft-toggle seam: the draft guard is covered in test_merge_guard.py."""
+    seams = _seams()
+    result = run_skill(
+        RunConfig(monitor_ordinal=3, frozen_head=True, findings=[_verified()], **seams)
+    )
+    assert {name: s.calls for name, s in seams.items()} == dict.fromkeys(seams, 0)
+    assert (result.push_count, result.applied_edits, result.reply_count) == (0, 0, 0)
+    assert result.state == MonitorState.PROPOSED
+
+    # The permitted fallback review: the oversized-PR seam may still run, but the
+    # fallback must not edit, push or reply either (it reads the same clamped level).
+    seams, review = _seams(), _Recorder()
+    result = run_skill(
+        RunConfig(
+            monitor_ordinal=3,
+            frozen_head=True,
+            review_state="declined",
+            fallback_findings=[_verified()],
+            invoke_auggie_review=review,
+            **seams,
+        )
+    )
+    assert review.calls == 1
+    assert {name: s.calls for name, s in seams.items()} == dict.fromkeys(seams, 0)
+    assert (result.push_count, result.applied_edits) == (0, 0)
+    assert result.state == MonitorState.PROPOSED
+
+    # Control: without the flag the same fallback at level 3 does push, so the zero
+    # counts above come from the clamp and not from the fixture.
+    seams = _seams()
+    run_skill(
+        RunConfig(
+            monitor_ordinal=3,
+            review_state="declined",
+            fallback_findings=[_verified()],
+            **seams,
+        )
+    )
+    assert seams["apply_edits"].calls >= 1 and seams["do_push"].calls >= 1
+
+
+@pytest.mark.autonomy
+def test_frozen_head_report_is_not_the_fix_prompt():
+    """Issue 1276: a frozen run reports that the head is frozen and that fixes belong
+    elsewhere; it never offers "fix these? y/n"."""
+    result = run_skill(
+        RunConfig(monitor_ordinal=3, frozen_head=True, findings=[_verified()])
+    )
+    assert result.proposal == FROZEN_HEAD_REPORT != PROPOSE_PROMPT
+    assert "frozen" in result.proposal and "fixes belong" in result.proposal
+    assert "y/n" not in result.proposal
+    # the fallback path sets its proposal at its own site: same report there
+    fallback = run_skill(
+        RunConfig(
+            monitor_ordinal=3,
+            frozen_head=True,
+            review_state="declined",
+            fallback_findings=[_verified()],
+        )
+    )
+    assert fallback.proposal == FROZEN_HEAD_REPORT
+    # without the flag the level-1 proposal is unchanged
+    plain = run_skill(RunConfig(monitor_ordinal=1, findings=[_verified()]))
+    assert plain.proposal == PROPOSE_PROMPT

Codegraph context
index_state: fresh (graph:unresolved: caller rows are leads; dependents below come from Grep and Read)
checked_at: 2026-12-11T20:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: RunConfig and run_skill are built or called only by tests under tests/pr_submit/ (about 15 files) and re-exported by name from src/superclaude/pr_submit/__init__.py; the new RunConfig field is defaulted (frozen_head=False) so every existing call is valid. src/superclaude/pr_submit/conflicts.py:1159-1176 takes its own monitor_ordinal argument (not read from RunConfig) and is unchanged. fsm.py reads config.monitor_ordinal only inside _effective_ordinal now (checked with Grep). The tests/pr_submit suite as a whole was run: ./artifacts/t2-test.log:9.
Evidence log (package artifact, cite as ./artifacts/t2-test.log:<line>): /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t2-test.log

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
