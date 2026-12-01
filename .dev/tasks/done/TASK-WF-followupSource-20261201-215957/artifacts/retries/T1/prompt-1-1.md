6ece7f80cb573ad276791c0c47a600a132cee5c5
Review one task for spec compliance.

Task brief: ## Task 1: Define "area" and name the repository in ISSUE-TIERS.md

Edit `src/superclaude/core/ISSUE-TIERS.md`. Directly after the "Size anchors:" line (line 19) add one sentence: "An area is the first folder of a path (for example `docs` or `scripts`); where one folder holds separate parts side by side (one folder per skill, module or package), each part is its own area; two files in one area count once." Keep the Breadth row (line 12) unchanged, including its words "for a decision or a question" and "read or compared". In the "How to use the template" paragraph (line 36) append ` --repo <owner/repo>` to the end of `gh issue create --title "<title>" --body-file <the copy>` and to the end of `gh issue comment <number> --body-file <the cards copy>`, leaving the text before it unchanged.

Add tests to `tests/cli/test_issue_body_templates.py` next to `test_tiers_file_keeps_the_breadth_coupling_and_full_posting_rules` (line 239): one asserts the area sentence is in `ISSUE-TIERS.md`; one asserts that every `gh issue create` and `gh issue comment` command in the file continues, after its `--body-file <...>` argument, with ` --repo <owner/repo>`. The existing assertions at lines 253 and 263 must keep passing.

Acceptance criteria:
- T1.AC1: `src/superclaude/core/ISSUE-TIERS.md` contains the area sentence exactly once, directly after the "Size anchors:" line, and still contains "for a decision or a question" and "read or compared".
- T1.AC2: Both `gh issue` commands in `ISSUE-TIERS.md` end with ` --repo <owner/repo>`, and the file names no real repository (the forbidden-text test `test_tiers_file_is_shipped_installed_and_names_no_forbidden_text` still passes).
- T1.AC3: The two new tests in `tests/cli/test_issue_body_templates.py` pass, and each fails when its line is reverted (the area sentence removed, or ` --repo <owner/repo>` removed from either command).
- T1.AC4: `test_tiers_file_keeps_the_breadth_coupling_and_full_posting_rules` and `test_tiers_file_table_matches_the_complexity_framework` still pass.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- Edit only files under `src/superclaude/` and `tests/`, plus one line in `CHANGELOG.md`. Run `make sync-dev` after editing and never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- The new core files must stay repository-neutral: `src/superclaude/core/ISSUE-TIERS.md` and `src/superclaude/core/ISSUE-FULL.md` name no repository, no `src/superclaude/`, no `/home/` and no "clickup" (`test_tiers_file_is_shipped_installed_and_names_no_forbidden_text` and the forbidden-text tests enforce this). Use the placeholder `<owner/repo>`, never a real repository name.
- Do not change the feature templates (`issue-feature-simple.md`, `issue-feature-complex.md`), the L5 line of `ISSUE-FULL.md`, or the existing pinned substrings `gh issue comment <number> --body-file <the cards copy>` and `--title "<title>" --body-file <the copy>`.
- Rule 10 in `src/superclaude/core/CLAUDE.md` stays exactly one line.
Start sha: 6ece7f80cb573ad276791c0c47a600a132cee5c5
Diff against the start snapshot: 
diff --git a/src/superclaude/core/ISSUE-TIERS.md b/src/superclaude/core/ISSUE-TIERS.md
index f70fa1ddc..87e29bd7b 100644
--- a/src/superclaude/core/ISSUE-TIERS.md
+++ b/src/superclaude/core/ISSUE-TIERS.md
@@ -16,7 +16,7 @@ Score each decision of the issue on its own with the seven factors below, 0 to 3
 | Authority | Who must decide beyond the normal review | the doer decides | the owner and another person or outside party must agree, or the decision changes a rule that binds others (1: one named person outside the review; 2: the owner chooses or approves) |
 | Options | Credible alternatives and how close they are | one credible way | four or more ways, or close ways that cannot be compared without a trial (1: two ways, one clearly better; 2: two or three close ways) |
 
-Size anchors: 1 is over 1 and up to 4 hours; 2 is over 4 and up to 16 hours. Breadth: 1 is one area; 2 is two or three. Unknowns: 1 is under a quarter unverified; 2 is a quarter to three quarters.
+Size anchors: 1 is over 1 and up to 4 hours; 2 is over 4 and up to 16 hours. Breadth: 1 is one area; 2 is two or three. Unknowns: 1 is under a quarter unverified; 2 is a quarter to three quarters. An area is the first folder of a path (for example `docs` or `scripts`); where one folder holds separate parts side by side (one folder per skill, module or package), each part is its own area; two files in one area count once.
 
 ## The tier
 
@@ -33,4 +33,4 @@ The cutoffs are provisional: they were fitted on 24 labelled issues and Lite is
 
 ## How to use the template
 
-Copy the file to a temporary file, fill every section in the copy, and run `gh issue create --title "<title>" --body-file <the copy>`. Never edit the installed template. For the Full tier the file holds two parts: put Part 1 (the issue body) in the copy you pass to `gh issue create`, put Part 2 (the decision-cards comment) in a second copy, and post that second copy as the first comment on the new issue with `gh issue comment <number> --body-file <the cards copy>`. Nothing is posted, pushed or merged without the owner's typed go in chat.
+Copy the file to a temporary file, fill every section in the copy, and run `gh issue create --title "<title>" --body-file <the copy> --repo <owner/repo>`. Never edit the installed template. For the Full tier the file holds two parts: put Part 1 (the issue body) in the copy you pass to `gh issue create`, put Part 2 (the decision-cards comment) in a second copy, and post that second copy as the first comment on the new issue with `gh issue comment <number> --body-file <the cards copy> --repo <owner/repo>`. Nothing is posted, pushed or merged without the owner's typed go in chat.

diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index 44307e640..612751705 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -7,6 +7,7 @@ test_how_we_work_install.py::test_known_core_set_matches_shipped.
 
 from __future__ import annotations
 
+import re
 from pathlib import Path
 
 import pytest
@@ -253,6 +254,32 @@ def test_tiers_file_keeps_the_breadth_coupling_and_full_posting_rules():
     assert "gh issue comment <number> --body-file <the cards copy>" in text
 
 
+def test_tiers_file_defines_an_area():
+    """Review finding of PR 1032: Breadth counts areas, so the shipped text says what one is."""
+    text = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
+    sentence = (
+        "An area is the first folder of a path (for example `docs` or `scripts`); "
+        "where one folder holds separate parts side by side (one folder per skill, "
+        "module or package), each part is its own area; two files in one area count once."
+    )
+    assert text.count(sentence) == 1
+    lines = text.splitlines()
+    anchors = next(
+        i for i, line in enumerate(lines) if line.startswith("Size anchors:")
+    )
+    assert sentence in lines[anchors]
+
+
+def test_tiers_file_gh_issue_commands_name_the_repository():
+    """Review finding of PR 1032: a bare gh command in a fork checkout can pick the parent repository."""
+    text = (_CORE / "ISSUE-TIERS.md").read_text(encoding="utf-8")
+    # Only the two spans that are commands (they carry --body-file); a bare `gh issue create` is a mention.
+    commands = re.findall(r"`(gh issue (?:create|comment)[^`]*--body-file[^`]*)`", text)
+    assert len(commands) == 2, commands
+    for command in commands:
+        assert command.endswith(" --repo <owner/repo>"), command
+
+
 def test_claude_md_has_exactly_one_issue_rule_line():
     all_lines = _CLAUDE.read_text(encoding="utf-8").splitlines()
     hits = [i for i, line in enumerate(all_lines) if "gh issue create" in line]

diff --git a/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t1-tests.log b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t1-tests.log
new file mode 100644
index 000000000..3138d5399
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t1-tests.log
@@ -0,0 +1,22 @@
+== edited file
+
+tests/cli/test_issue_body_templates.py ........                          [100%]
+
+======================= 8 passed, 19 deselected in 0.60s =======================
+== mutation 1: area sentence removed
+=========================== short test summary info ============================
+FAILED tests/cli/test_issue_body_templates.py::test_tiers_file_defines_an_area
+======================= 1 failed, 26 deselected in 0.64s =======================
+== mutation 2: --repo removed from the comment command
+=========================== short test summary info ============================
+FAILED tests/cli/test_issue_body_templates.py::test_tiers_file_gh_issue_commands_name_the_repository
+======================= 1 failed, 26 deselected in 0.72s =======================
+== mutation 3: --repo removed from the create command
+=========================== short test summary info ============================
+FAILED tests/cli/test_issue_body_templates.py::test_tiers_file_gh_issue_commands_name_the_repository
+======================= 1 failed, 26 deselected in 1.12s =======================
+== restored
+restored-identical
+tests/cli/test_issue_body_templates.py ...........................       [100%]
+
+============================== 27 passed in 0.68s ==============================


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
