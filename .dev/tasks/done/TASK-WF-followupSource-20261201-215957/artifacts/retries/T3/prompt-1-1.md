8632d0662256c807baa44a8e88ccd580eb5e1f82
Review one task for spec compliance.

Task brief: ## Task 3: Make the Full template's sync and lint gates placeholders

Edit `src/superclaude/core/ISSUE-FULL.md`. In the layered definition of done (lines 229 to 234) change the L2 item to `**L2, sync:** {{REQUIRED. the command that regenerates and verifies generated or mirrored files, and what a clean result is; or N/A: no generated files}}` and the L4 item to `**L4, lint:** {{REQUIRED. the lint or type-check command; or N/A: none configured}}`, each keeping its existing checkbox prefix and bold label. In the guardrails paragraph (line 118) replace "plus whatever `make sync-dev` regenerates under ignored paths" with "plus {{OPTIONAL. files the repository's sync step regenerates under ignored paths; or N/A: none}}". Leave the L1, L3, L5 and L6 items alone. Add a test to `tests/cli/test_issue_body_templates.py` (next to `test_full_file_guide_and_judge_changes`, line 165) asserting that `ISSUE-FULL.md` contains none of `make sync-dev`, `make verify-sync` and `make lint`, and that its L2 and L4 items are `{{REQUIRED.` placeholders that offer an `N/A:` option.

Acceptance criteria:
- T3.AC1: `src/superclaude/core/ISSUE-FULL.md` contains none of `make sync-dev`, `make verify-sync` and `make lint`; its L2 and L4 items and the guardrails (a) clause read exactly as given above.
- T3.AC2: The new test passes and fails if any of the three Makefile phrases is put back.
- T3.AC3: `test_full_file_has_both_markers_once_body_before_cards`, `test_full_file_body_links_the_cards_by_their_exact_heading`, `test_full_file_guide_and_judge_changes` and `test_new_tier_file_is_shipped_installed_and_ends_with_its_marker` still pass, so the markers are unchanged and "Done when" stays inside the first 20,000 characters.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- Edit only files under `src/superclaude/` and `tests/`, plus one line in `CHANGELOG.md`. Run `make sync-dev` after editing and never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- The new core files must stay repository-neutral: `src/superclaude/core/ISSUE-TIERS.md` and `src/superclaude/core/ISSUE-FULL.md` name no repository, no `src/superclaude/`, no `/home/` and no "clickup" (`test_tiers_file_is_shipped_installed_and_names_no_forbidden_text` and the forbidden-text tests enforce this). Use the placeholder `<owner/repo>`, never a real repository name.
- Do not change the feature templates (`issue-feature-simple.md`, `issue-feature-complex.md`), the L5 line of `ISSUE-FULL.md`, or the existing pinned substrings `gh issue comment <number> --body-file <the cards copy>` and `--title "<title>" --body-file <the copy>`.
- Rule 10 in `src/superclaude/core/CLAUDE.md` stays exactly one line.
Start sha: 8632d0662256c807baa44a8e88ccd580eb5e1f82
Diff against the start snapshot: 
diff --git a/src/superclaude/core/ISSUE-FULL.md b/src/superclaude/core/ISSUE-FULL.md
index ffa7fb202..d5d7f3a20 100644
--- a/src/superclaude/core/ISSUE-FULL.md
+++ b/src/superclaude/core/ISSUE-FULL.md
@@ -115,7 +115,7 @@ Each premise carries one authority label. **Only these may be reported as "decid
 
 **Stop and ask the owner** when: you need any of D1 to D{{N}}; a step would write to GitHub, push, merge or run a forbidden command; a diff would leave the allowed files (guardrails G-a below); {{OPTIONAL. case-specific stop conditions, for example a pinned test must change}}; or a recheck contradicts the register.
 
-**Guardrails for {{Part A, or the part that changes files}}.** (a) Allowed files: {{REQUIRED. exact repo-relative paths, or N/A: no file changes}}, plus whatever `make sync-dev` regenerates under ignored paths. (b) Keep the diff small: {{REQUIRED. what the change is, with a proposed size limit in changed lines}}; a larger diff needs the owner's word. (c) No secrets, tokens or personal data in the body, the diff or any comment.
+**Guardrails for {{Part A, or the part that changes files}}.** (a) Allowed files: {{REQUIRED. exact repo-relative paths, or N/A: no file changes}}, plus {{OPTIONAL. files the repository's sync step regenerates under ignored paths; or N/A: none}}. (b) Keep the diff small: {{REQUIRED. what the change is, with a proposed size limit in changed lines}}; a larger diff needs the owner's word. (c) No secrets, tokens or personal data in the body, the diff or any comment.
 
 **Fact register** (re-run the command; "volatile" facts change within hours). For a defect, give each of these as its own row: the symptom, the place it shows (a `path:line`), the cause when it is known, and the command that reproduces it.
 
@@ -228,9 +228,9 @@ Issue links are `https://github.com/{{owner/repo}}/issues/<n>`; {{other-repo iss
 Run in this order; each layer must pass before the next.
 
 - [ ] **L1, focused test:** `{{command for the focused test}}`
-- [ ] **L2, sync:** `make sync-dev` then `make verify-sync` report no drift
+- [ ] **L2, sync:** {{REQUIRED. the command that regenerates and verifies generated or mirrored files, and what a clean result is; or N/A: no generated files}}
 - [ ] **L3, wider tests:** `{{command for the wider test run}}`
-- [ ] **L4, lint:** `make lint`
+- [ ] **L4, lint:** {{REQUIRED. the lint or type-check command; or N/A: none configured}}
 - [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the allowed files ({{names}}); nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`
 - [ ] **L6, review:** the pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/{{owner/repo of the fork}}/pull/`
 

diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index e80ecf18b..db053e16a 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -180,6 +180,19 @@ def test_full_file_guide_and_judge_changes():
     assert text.index("## Done when") < 20_000
 
 
+def test_full_file_gates_do_not_hard_code_one_repository_make_targets():
+    """Review finding of PR 1032: other repositories have no such Makefile targets."""
+    text = (_CORE / "ISSUE-FULL.md").read_text(encoding="utf-8")
+    for phrase in ("make sync-dev", "make verify-sync", "make lint"):
+        assert phrase not in text, phrase
+    lines = text.splitlines()
+    for label in ("**L2, sync:**", "**L4, lint:**"):
+        gate = next(line for line in lines if label in line)
+        placeholder = gate.split(label, 1)[1].strip()
+        assert placeholder.startswith("{{REQUIRED."), gate
+        assert "N/A:" in placeholder, gate
+
+
 _FACTORS = (
     "Size",
     "Breadth",

diff --git a/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t3-tests.log b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t3-tests.log
new file mode 100644
index 000000000..a736f929f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t3-tests.log
@@ -0,0 +1,27 @@
+1 file left unchanged
+== edited file
+tests/cli/test_issue_body_templates.py ............................      [100%]
+
+============================== 28 passed in 0.53s ==============================
+== make phrases left in the file (expect none)
+0
+== file size, position of Done when
+28200 src/superclaude/core/ISSUE-FULL.md
+15745:## Done when
+== mutation 1: make sync-dev put back in the guardrails clause
+=========================== short test summary info ============================
+FAILED tests/cli/test_issue_body_templates.py::test_full_file_gates_do_not_hard_code_one_repository_make_targets
+======================= 1 failed, 27 deselected in 0.55s =======================
+== mutation 2: L4 back to make lint
+=========================== short test summary info ============================
+FAILED tests/cli/test_issue_body_templates.py::test_full_file_gates_do_not_hard_code_one_repository_make_targets
+======================= 1 failed, 27 deselected in 0.60s =======================
+== mutation 3: L2 without an N/A option
+=========================== short test summary info ============================
+FAILED tests/cli/test_issue_body_templates.py::test_full_file_gates_do_not_hard_code_one_repository_make_targets
+======================= 1 failed, 27 deselected in 0.53s =======================
+restored-identical
+
+============================== 28 passed in 0.60s ==============================
+All checks passed!
+1 file already formatted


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
