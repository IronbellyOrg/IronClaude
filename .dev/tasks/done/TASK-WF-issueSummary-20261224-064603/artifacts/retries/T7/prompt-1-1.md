c4e999e5d7d15c0b5b092e777e5a0a71a1570d18
Review one task for spec compliance.

Task brief: ## Task 7: Remove the old allowed-files rule from the three remaining templates

The list is a guide, not a boundary, so no template may require one at filing or tell a worker to stop for leaving it. In `src/superclaude/core/ISSUE-STANDARD.md`: the "Repo:" line keeps repo, base branch and the changed-lines limit and drops "Allowed files"; the test, lint and sync check drops "Only the allowed files changed" and its command; the stop line drops "a diff would leave the allowed files". In `src/superclaude/core/ISSUE-FULL.md`: drop "a diff would leave the allowed files (guardrails G-a below)" from the stop paragraph; drop guardrail (a) and re-letter (b) and (c); the L5 hygiene line checks that the staged files are the ones this work changed on purpose and keeps its rule about `.claude/` and `~/.claude/`. In `src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md`: replace "Allowed files: none, a row edits nothing." with "A row edits nothing." Source: "The core issue templates `ISSUE-STANDARD.md` and `ISSUE-FULL.md` and one release-testing template still carry allowed-files text".

Acceptance criteria:
- A case-insensitive search for `allowed files` in the three templates finds nothing, and a test in `tests/skills/test_issue_protocol.py` beside `test_filing_text_holds_no_allowed_files_rule` holds them to that.
- `uv run pytest tests/cli/test_issue_body_templates.py tests/cli/test_ask_format.py tests/skills/test_issue_template_consistency.py tests/skills/test_issue_protocol.py` passes, as do the release-testing tests found by `grep -rl test-body tests`.
- `make sync-dev` and `make verify-sync` pass, and `make lint` passes.

AC ids:
T7.AC1: A case-insensitive search for `allowed files` in the three templates finds nothing, and a test in `tests/skills/test_issue_protocol.py` beside `test_filing_text_holds_no_allowed_files_rule` holds them to that.
T7.AC2: `uv run pytest tests/cli/test_issue_body_templates.py tests/cli/test_ask_format.py tests/skills/test_issue_template_consistency.py tests/skills/test_issue_protocol.py` passes, as do the release-testing tests found by `grep -rl test-body tests`.
T7.AC3: `make sync-dev` and `make verify-sync` pass, and `make lint` passes.
Global constraints: - Change code, text and tests only. Run no model eval, no `eval_allowed_files.py run` without `--dry-run`, and no other paid model call.
- The study folder `.dev/tasks/done/TASK-WF-issue1616MoveThe-20261222-190407/` is read only: do not edit, re-lock or re-score anything in it. Its lock check failing after this change is expected.
- The three leftovers are in scope. Coordinator direction of 2026-12-24, word for word: "The three leftovers of issue 1616 are part of this work: do them without asking again. For the time limit of the list builder use 20 minutes (it took about 9 per issue in the test); on a timeout the claim goes on without the list and says so. The finished study of 1616 stays locked and unedited."
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`. Never edit or stage `.claude/`, never run `superclaude install` and never copy files into `~/.claude`.
- Do not change `src/superclaude/agents/issue-allowed-files.md` (its body is pinned by a hash) or `src/superclaude/skills/sc-issue-protocol/refs/allowed-files.md`.
Start sha: c4e999e5d7d15c0b5b092e777e5a0a71a1570d18
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064603/artifacts/t7-test.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064603/artifacts/t7-test.log
new file mode 100644
index 000000000..34bd1b2e1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-064603/artifacts/t7-test.log
@@ -0,0 +1,45 @@
+$ uv run pytest (named tests) tests/asks/test_decision_matching.py tests/skills/test_release_testing_coverage.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_templates.py tests/skills/test_issue_protocol.py 
+........................................................................ [ 46%]
+........................................................................ [ 54%]
+........................................................................ [ 62%]
+........................................................................ [ 69%]
+........................................................................ [ 77%]
+........................................................................ [ 85%]
+........................................................................ [ 93%]
+...............................................................          [100%]
+=============================== warnings summary ===============================
+tests/ci_support/lanes.py:134
+  /home/coder/workspaces/worktrees/IronClaude/issue-1694/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1694/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1694
+    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
+
+-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
+927 passed, 1 warning in 123.81s (0:02:03)
+$ make sync-dev
+   Agents:    58 files
+   Commands:  46 files
+   Hooks:     22 files
+   Templates: 51 files
+   Output styles: 2 files
+exit=0
+$ make verify-sync
+
+=== Installer Registration ===
+  ✅ _FRESHNESS_SCRIPTS matches src/superclaude/hooks/scripts/*.sh and *.js
+
+=== Hooks Cross-Consistency ===
+  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes
+
+✅ All components in sync.
+exit=0
+$ make lint
+
+=== Summary ===
+  Errors:   0
+  Warnings: 5
+  ✅ PASS — architecture policy compliant (5 warning(s))
+Running linter...
+scripts/ruff.sh check .
+All checks passed!
+exit=0
+$ ruff format --check
+1 file already formatted
diff --git a/src/superclaude/core/ISSUE-FULL.md b/src/superclaude/core/ISSUE-FULL.md
index 95d21ac69..e15aaf577 100644
--- a/src/superclaude/core/ISSUE-FULL.md
+++ b/src/superclaude/core/ISSUE-FULL.md
@@ -115,9 +115,9 @@ Each premise carries one authority label. **Only these may be reported as "decid
 
 **Preflight.** Before anything else run the {{n}} commands in the Pick-up note under "Re-check these first". If any output differs from the fact register, say so in your first message and stop.
 
-**Stop and ask the owner** when: you need any of D1 to D{{N}}; a step would write to GitHub, push, merge or run a forbidden command; a diff would leave the allowed files (guardrails G-a below); {{OPTIONAL. case-specific stop conditions, for example a pinned test must change}}; or a recheck contradicts the register.
+**Stop and ask the owner** when: you need any of D1 to D{{N}}; a step would write to GitHub, push, merge or run a forbidden command; {{OPTIONAL. case-specific stop conditions, for example a pinned test must change}}; or a recheck contradicts the register.
 
-**Guardrails for {{Part A, or the part that changes files}}.** (a) Allowed files: {{REQUIRED. exact repo-relative paths, or N/A: no file changes}}, plus {{OPTIONAL. files the repository's sync step regenerates under ignored paths; or N/A: none}}. (b) Keep the diff small: {{REQUIRED. what the change is, with a proposed size limit in changed lines}}; a larger diff needs the owner's word. (c) No secrets, tokens or personal data in the body, the diff or any comment.
+**Guardrails for {{Part A, or the part that changes files}}.** (a) Keep the diff small: {{REQUIRED. what the change is, with a proposed size limit in changed lines}}; a larger diff needs the owner's word. (b) No secrets, tokens or personal data in the body, the diff or any comment.
 
 **Fact register** (re-run the command; "volatile" facts change within hours). For a defect, give each of these as its own row: the symptom, the place it shows (a `path:line`), the cause when it is known, and the command that reproduces it.
 
@@ -233,7 +233,7 @@ Run in this order; each layer must pass before the next.
 - [ ] **L2, sync:** {{REQUIRED. the command that regenerates and verifies generated or mirrored files, and what a clean result is; or N/A: no generated files}}
 - [ ] **L3, wider tests:** `{{command for the wider test run}}`
 - [ ] **L4, lint:** {{REQUIRED. the lint or type-check command; or N/A: none configured}}
-- [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the allowed files ({{names}}); nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`
+- [ ] **L5, hygiene:** `git diff --cached --name-only` lists only the files this work changed on purpose ({{names}}); nothing under `.claude/` (except `.claude/settings.json`) or `~/.claude/`
 - [ ] **L6, review:** the pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/{{owner/repo of the fork}}/pull/`
 
 - [ ] {{OPTIONAL. **Success measure:** the command or query that shows the change worked after release, and what a pass looks like; or N/A: no measure}}
diff --git a/src/superclaude/core/ISSUE-STANDARD.md b/src/superclaude/core/ISSUE-STANDARD.md
index 838c036a6..8af3b8d0a 100644
--- a/src/superclaude/core/ISSUE-STANDARD.md
+++ b/src/superclaude/core/ISSUE-STANDARD.md
@@ -46,7 +46,7 @@
 
 ## Relevant files and links
 
-- Repo: <owner/repo>. Base branch: <branch>. Allowed files: <REQUIRED. Exact repo-relative paths, or "N/A: no file changes">; keep the diff under <n> changed lines.
+- Repo: <owner/repo>. Base branch: <branch>. Keep the diff under <n> changed lines.
 - <path or link>: <OPTIONAL, repeat. What it is for here, and what must not be edited.>
 - Related issues and pull requests: <#number with its state and how it overlaps, or "N/A: none">.
 
@@ -54,7 +54,7 @@
 
 - [ ] <REQUIRED. A checkable condition with the command that proves it: `<command>`.>
 - [ ] <REQUIRED. Name a test that fails without the change and passes with it: `<command>`, or "N/A: no automated test fits, and the manual check is: <what to run and what a pass looks like>".>
-- [ ] <Tests, lint and sync pass: `<command>`. Only the allowed files changed: `git diff --cached --name-only`.>
+- [ ] <Tests, lint and sync pass: `<command>`.>
 - [ ] The pull request goes through `/sc:pr-submit --monitor 3` after the owner's typed go, and its URL starts with `https://github.com/<owner/repo>/pull/`.
 
 ## Pick-up note
@@ -68,7 +68,7 @@ You are coming in blind. <REQUIRED. What is built and what is not, in one senten
 **Forbidden, and stop and ask the owner when:**
 
 - You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
-- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
+- You need an answer to a decision above, or a re-check contradicts the fact list.
 - <OPTIONAL. Case bans: commands not to run, files not to edit, sessions not to touch; or "N/A: none".>
 - No secrets, tokens or personal data in the body, a diff or a comment.
 
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md b/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
index 25217b48c..7d5f90033 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/test-body.md
@@ -19,7 +19,7 @@ Covers: {{COVERS}}. Paths: {{PATHS}}.
 ## Related Issues/PRs
 Parent: #{{PARENT}}. Promotion pull request: #{{PROMOTION_PR}}; no search is run.
 ## Fix approach
-Status: proposed at filing; not an approved plan. Repo: {{REPO}}. Base branch: {{STAGING}}. Allowed files: none, a row edits nothing.
+Status: proposed at filing; not an approved plan. Repo: {{REPO}}. Base branch: {{STAGING}}. A row edits nothing.
 Commands: run `{{STEPS}}`. Step: on a FAIL file a bug issue (the fix loop in `refs/run.md` of the skill). Drawback: one run of the row. Rollback: none, it only reads.
 ## Test plan
 - Tests to run: {{TESTS}}
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 306062c54..0cf0e3923 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -1058,6 +1058,18 @@ def test_filing_text_holds_no_allowed_files_rule(relative):
     assert allowed_files_rule_hits(_text(SKILL_DIR / relative)) == []
 
 
+@pytest.mark.parametrize(
+    "relative",
+    [
+        "core/ISSUE-STANDARD.md",
+        "core/ISSUE-FULL.md",
+        "skills/sc-release-testing-protocol/templates/test-body.md",
+    ],
+)
+def test_other_issue_templates_hold_no_allowed_files_rule(relative):
+    assert allowed_files_rule_hits(_text(ROOT / "src/superclaude" / relative)) == []
+
+
 def test_allowed_files_check_reports_the_old_template_sentence():
     text = _text(TEMPLATES / "issue-bug-simple.md")
     anchor = "Repo: <owner/repo>. Base branch: <branch>.\n"

Codegraph context
index_state: stale
checked_at: 2026-12-24T19:09:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1694
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1694
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no dependent outside the touched files needs a change.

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
