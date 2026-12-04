54d917beaaa32b4596897f37dabb1df1216b3eb6
Review one task for spec compliance.

Task brief: ## Task 4: Send bug issues through the fix plan before implementation

Edit `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md` (line 93) and `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md` (line 63), identically: replace the Commands line with `Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.` Leave every other line of both files, and both feature templates, unchanged. In `tests/skills/test_issue_protocol.py` add a parametrized test next to `test_bug_fix_approach_starts_with_troubleshoot_and_uses_real_flags` (line 889), over `_BUG_STEMS`, asserting the Commands line contains ` --fix, then /sc:implement <plan path printed by the planning step>`. The existing flag test must keep passing: `--fix` exists in `src/superclaude/commands/troubleshoot.md`.

Acceptance criteria:
- T4.AC1: Both bug templates carry the new Commands line byte for byte, and `test_plan_block_is_identical_in_each_pair_and_across_all_four` still passes.
- T4.AC2: `test_bug_fix_approach_starts_with_troubleshoot_and_uses_real_flags` passes for both bug templates, and the new test passes and fails if `--fix` is removed from either template.
- T4.AC3: `test_feature_commands_line_keeps_the_generic_route` still passes, and `make sync-dev` followed by `make verify-sync` reports `.claude/` in sync with `src/superclaude/`.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- Edit only files under `src/superclaude/` and `tests/`, plus one line in `CHANGELOG.md`. Run `make sync-dev` after editing and never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- The new core files must stay repository-neutral: `src/superclaude/core/ISSUE-TIERS.md` and `src/superclaude/core/ISSUE-FULL.md` name no repository, no `src/superclaude/`, no `/home/` and no "clickup" (`test_tiers_file_is_shipped_installed_and_names_no_forbidden_text` and the forbidden-text tests enforce this). Use the placeholder `<owner/repo>`, never a real repository name.
- Do not change the feature templates (`issue-feature-simple.md`, `issue-feature-complex.md`), the L5 line of `ISSUE-FULL.md`, or the existing pinned substrings `gh issue comment <number> --body-file <the cards copy>` and `--title "<title>" --body-file <the copy>`.
- Rule 10 in `src/superclaude/core/CLAUDE.md` stays exactly one line.
Start sha: 54d917beaaa32b4596897f37dabb1df1216b3eb6
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
index 8bab8fdf3..2abaa2c7c 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
@@ -90,7 +90,7 @@ Repo: <owner/repo>. Base branch: <branch>.
 
 Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
 
-Commands, in order: /sc:troubleshoot "<symptom>" --scope <path>, then /sc:implement, then /sc:pr-submit --monitor 3.
+Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.
 
 Steps, in order:
 

diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
index 2c5e40a03..44bbc7c77 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
@@ -60,7 +60,7 @@ Repo: <owner/repo>. Base branch: <branch>.
 
 Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
 
-Commands, in order: /sc:troubleshoot "<symptom>" --scope <path>, then /sc:implement, then /sc:pr-submit --monitor 3.
+Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.
 
 Steps, in order:
 

diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 8e6a6a818..53ade7a14 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -903,6 +903,17 @@ def test_bug_fix_approach_starts_with_troubleshoot_and_uses_real_flags(stem):
     assert missing == []
 
 
+@pytest.mark.parametrize("stem", _BUG_STEMS)
+def test_bug_fix_approach_plans_before_it_implements(stem):
+    """Review finding of PR 1032: without --fix, /sc:troubleshoot ends at a report and builds no plan."""
+    line = next(
+        x
+        for x in _text(TEMPLATES / f"{stem}.md").splitlines()
+        if x.startswith("Commands, in order:")
+    )
+    assert " --fix, then /sc:implement <plan path printed by the planning step>" in line
+
+
 @pytest.mark.parametrize("stem", _FEATURE_STEMS)
 def test_feature_commands_line_keeps_the_generic_route(stem):
     line = next(

diff --git a/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t4-tests.log b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t4-tests.log
new file mode 100644
index 000000000..ffe7500c0
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t4-tests.log
@@ -0,0 +1,30 @@
+1 file left unchanged
+== edited files
+......................                                                   [100%]
+
+============================= 390 passed in 1.52s ==============================
+== identical Commands line in both bug templates, feature templates unchanged
+      2 Commands, in order: /sc:troubleshoot "<symptom>" --scope <path> --fix, then /sc:implement <plan path printed by the planning step>, then /sc:pr-submit --monitor 3.
+0
+== mutation: --fix removed from bug-simple
+=========================== short test summary info ============================
+FAILED tests/skills/test_issue_protocol.py::test_bug_fix_approach_plans_before_it_implements[issue-bug-simple]
+================= 1 failed, 1 passed, 331 deselected in 0.47s ==================
+== mutation: --fix removed from bug-complex
+=========================== short test summary info ============================
+FAILED tests/skills/test_issue_protocol.py::test_bug_fix_approach_plans_before_it_implements[issue-bug-complex]
+================= 1 failed, 1 passed, 331 deselected in 0.42s ==================
+restored-identical
+
+============================= 390 passed in 1.50s ==============================
+All checks passed!
+1 file already formatted
+== sync-dev
+   Commands:  36 files
+   Hooks:     20 files
+   Templates: 52 files
+== verify-sync
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.


Codegraph context: index_state: fresh; checked_at: 2026-12-01T22:02:36Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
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
