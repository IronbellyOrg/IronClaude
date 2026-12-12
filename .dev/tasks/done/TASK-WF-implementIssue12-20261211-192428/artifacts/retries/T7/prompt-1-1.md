648173b8b852944014b4fae690374489e2afa309
Review one task for spec compliance.

Task brief: 
## Task 7: Pin the flag name in the command file, the skill and the state-machine reference

Depends on: Task 4, Task 5, Task 6

Covers issue 1276 criterion 6, first half. Add `test_frozen_head_is_named_in_command_skill_and_state_machine_ref` to `tests/pr_submit/test_static_grep.py` using its `REPO_ROOT` and `SKILL_DIR` constants (lines 26 and 27): assert that `--frozen-head` appears in the command file's argument hint and Options row, in the skill's Required Input row, new Wave 0 bullet and Will Not Do line, and that `refs/state-machine.md` names the frozen-head clamp.

Acceptance criteria:
- T7.AC1: The test passes with the three files as edited by Tasks 4 to 6 and fails if any one of the three files loses its mention (check by reasoning over each assertion, one per file and location).
- T7.AC2: `uv run pytest tests/pr_submit/test_static_grep.py -k frozen_head` passes both new tests of that file.
Global constraints: 
## Constraints

- Scope is design section 19 (D19.1 to D19.6, with separable item PS-1b) and nothing else. Sources, in the order they were read: the closed design `.dev/designs/20261210-release-testing/design.md` section 19, section 12 items PS-1 and PS-1b, section 15 rows 26 and 27 (what was cut) and `summary.md` section 4, all in the release-testing-skill worktree; the brainstorm `.dev/brainstorms/20261210-release-testing/merged-requirements.md`; the pr-submit research `.dev/designs/20261210-release-testing/research/pr-submit.md` section 8 candidate A; the issue 1276 body, whose acceptance criteria name the 10 tests. Line numbers in the research are from 10 Dec and have moved; this plan uses the lines read in this checkout on 11 Dec.
- Do not re-add cut items: no hook that blocks a push, no replies or resolves on a frozen pull request, no rule keyed on a branch name, no new state or event that records a finding and opens a fix pull request. The clamp is a protocol rule the model follows, not a mechanical block.
- Do not reword the existing Wave 4, Wave 6 or Wave 6b bullets of the pr-submit skill, the existing Wave 0 plan gate bullet or the Wave 0 merge-guard bullet: tests pin them. New text goes in new bullets, rows and lines.
- `src/superclaude/pr_submit/fsm.py` is the reference model that tests call; the model-run waves live in the skill prose. `src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md` must stay free of shell and version-control tokens (`test_tn50_core_pure_no_gh_git_tokens` stays green unchanged).
- No edit to `CLAUDE.md`, `docs/developer-guide/release-procedure.md` or any release-testing file. No run-log event, state or persisted field is added, so nothing records the flag for a resumed run.
- Edit only under `src/superclaude/`, `docs/user-guide/` and `tests/pr_submit/`. `.claude/` copies come from `make sync-dev` only and are never staged.
- The pull request is opened later by `/sc:pr-submit --monitor 3` (not frozen), targeting integration and naming issue 1276 in the body; no gate or validator file is touched, so no Generator-Constraint section is expected.
Start sha: 648173b8b852944014b4fae690374489e2afa309
Diff against the start snapshot: 
diff --git a/tests/pr_submit/test_static_grep.py b/tests/pr_submit/test_static_grep.py
index 8b59c51d4..382fed9ff 100644
--- a/tests/pr_submit/test_static_grep.py
+++ b/tests/pr_submit/test_static_grep.py
@@ -925,3 +925,34 @@ def test_frozen_head_wave0_bullet_says_the_plan_gate_is_skipped():
         ln for ln in skill.splitlines() if ln.startswith("- **Wave 0 plan gate")
     )
     assert "a convergence point, not a deterministic layer" in gate
+
+
+def test_frozen_head_is_named_in_command_skill_and_state_machine_ref():
+    """Issue 1276: the flag is named in the command file (hint, Options row, Activation
+    list, Will Not boundary), in the skill (Required Input row, Wave 0 bullet, Will Not
+    Do list) and in the state-machine reference (one paragraph, no new state)."""
+    command = (REPO_ROOT / "src/superclaude/commands/pr-submit.md").read_text(
+        encoding="utf-8"
+    )
+    skill = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
+    machine = (SKILL_DIR / "refs" / "state-machine.md").read_text(encoding="utf-8")
+    flag = "`--frozen-head`"
+
+    hint = next(ln for ln in command.splitlines() if ln.startswith("argument-hint:"))
+    assert "[--frozen-head]" in hint
+    assert any(ln.startswith("| `--frozen-head` |") for ln in command.splitlines())
+    activation = command.split("## Activation", 1)[1].split("## Boundaries", 1)[0]
+    assert flag in activation
+    will_not = next(ln for ln in command.splitlines() if ln.startswith("**Will Not:**"))
+    assert flag in will_not
+
+    assert any(ln.startswith("| `--frozen-head` |") for ln in skill.splitlines())
+    assert any(
+        ln.startswith("- **Wave 0 frozen head") and flag in ln
+        for ln in skill.splitlines()
+    )
+    will_not_do = skill.split("## Will Not Do", 1)[1].split("## Error Handling", 1)[0]
+    assert flag in will_not_do
+
+    assert "**Frozen head (`--frozen-head`" in machine
+    assert "adds no new state" in machine

Codegraph context
index_state: fresh (graph:unresolved: dependents below come from Grep and Read)
checked_at: 2026-12-11T20:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
projectPath: /home/coder/workspaces/worktrees/IronClaude/release-frozen-head
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: this task adds one test to tests/pr_submit/test_static_grep.py, using its REPO_ROOT and SKILL_DIR constants (lines 26-27). It reads src/superclaude/commands/pr-submit.md, SKILL.md and refs/state-machine.md as edited by Tasks 4 to 6 (not in this diff). No source symbol changes. The mutation checks in ./artifacts/t7-test.log:1-7 remove one mention at a time in memory and show the test failing each time.
Evidence log (package artifact, cite as ./artifacts/t7-test.log:<line>): /home/coder/workspaces/worktrees/IronClaude/release-frozen-head/.dev/tasks/to-do/TASK-WF-implementIssue12-20261211-192428/artifacts/t7-test.log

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
