8a9515594220779d6e08135f3e6fea70b5593b66
Review one task for spec compliance.

Task brief: 
## Task 3: Prove the effective level keeps the draft guard inactive

Depends on: Task 1

Covers issue 1276 criterion 4. Add `test_frozen_head_ordinal_leaves_the_guard_inert` to `tests/pr_submit/test_merge_guard.py`, using its existing `engage(...)` helper (line 720) and the matching release helper near line 830: take the `monitor` that `parse_args(["--monitor", "3", "--frozen-head"])` returns, pass it as `ordinal` to `merge_guard.engage_decision` and `merge_guard.release_decision`, and assert both return `A.NOOP` with reason `ordinal`, as `test_engage_row_1_inert` and `test_release_row_1_inert` do for other ordinals. `src/superclaude/pr_submit/merge_guard.py` is not edited.

Acceptance criteria:
- T3.AC1: The engage and release decisions for the effective frozen ordinal are `NOOP` with reason `ordinal`, so no draft toggle is requested.
- T3.AC2: The same call with `parse_args(["--monitor", "3"]).monitor` (not frozen) does not return the `ordinal` NOOP, so the test fails if the clamp is removed.
- T3.AC3: `uv run pytest tests/pr_submit/test_merge_guard.py -k frozen_head` passes and the rest of `test_merge_guard.py` is unchanged and green.
Global constraints: 
## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.
Start sha: 8a9515594220779d6e08135f3e6fea70b5593b66
Diff against the start snapshot: 
diff --git a/tests/pr_submit/test_merge_guard.py b/tests/pr_submit/test_merge_guard.py
index daac1c992..e75ec9e94 100644
--- a/tests/pr_submit/test_merge_guard.py
+++ b/tests/pr_submit/test_merge_guard.py
@@ -9,6 +9,7 @@ import pytest
 
 from superclaude.pr_submit import conflicts, recovery
 from superclaude.pr_submit import merge_guard as mg
+from superclaude.pr_submit.fsm import parse_args
 from superclaude.pr_submit.models import EventType
 
 MODULE = Path(mg.__file__)
@@ -852,6 +853,23 @@ def test_release_row_1_inert(overrides, reason):
     check(release(**overrides), A.NOOP, reason)
 
 
+@pytest.mark.parametrize("requested", [3, 2, 1])
+def test_frozen_head_ordinal_leaves_the_guard_inert(requested):
+    """Issue 1276: `--frozen-head` clamps the requested level to 1, so the draft guard
+    makes no engage and no release decision: no draft toggle on a frozen PR."""
+    effective = parse_args(["--monitor", str(requested), "--frozen-head"]).monitor
+    assert effective == 1
+    check(engage(ordinal=effective), A.NOOP, "ordinal")
+    check(release(ordinal=effective), A.NOOP, "ordinal")
+    # control: the same request without the flag keeps its level, and at level 3 the
+    # guard acts, so the inert result above comes from the clamp.
+    unfrozen = parse_args(["--monitor", str(requested)]).monitor
+    assert unfrozen == requested
+    if requested == 3:
+        assert engage(ordinal=unfrozen).action != A.NOOP
+        assert release(ordinal=unfrozen).action != A.NOOP
+
+
 @pytest.mark.parametrize(
     "state",
     [

Codegraph context
index_state: fresh (graph:unresolved: dependents below come from Grep and Read)
checked_at: 2026-12-11T20:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task adds one test and one import of parse_args (already defined in src/superclaude/pr_submit/fsm.py, Task 1). It changes no symbol of merge_guard.py (not in the diff); engage_decision and release_decision are called unchanged through the file's own engage() and release() helpers at tests/pr_submit/test_merge_guard.py:720 and :828.
Evidence log (package artifact, cite as ./artifacts/t3-test.log:<line>): /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t3-test.log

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
