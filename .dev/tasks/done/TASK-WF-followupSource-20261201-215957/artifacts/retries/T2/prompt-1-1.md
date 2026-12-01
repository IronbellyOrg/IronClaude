94f81433993818a91ce9239916f78962f2be68da
Review one task for spec compliance.

Task brief: ## Task 2: Name the repository in rule 10 of the distributed CLAUDE.md

Depends on: Task 1

Edit rule 10 on line 43 of `src/superclaude/core/CLAUDE.md`: append ` --repo <owner/repo>` directly after `--body-file <the copy>` inside the `gh issue create ...` command, so the sentence reads `run \`gh issue create --title "<title>" --body-file <the copy> --repo <owner/repo>\`` and everything else on the line is unchanged (the clause "never edit the installed template" stays). Extend `test_claude_md_has_exactly_one_issue_rule_line` (line 256 of `tests/cli/test_issue_body_templates.py`) so it also asserts that the rule-10 line contains `--body-file <the copy> --repo <owner/repo>`; its existing pin `--title "<title>" --body-file <the copy>` (line 263) must still hold.

Acceptance criteria:
- T2.AC1: Rule 10 in `src/superclaude/core/CLAUDE.md` is still a single line and contains `gh issue create --title "<title>" --body-file <the copy> --repo <owner/repo>`.
- T2.AC2: `test_claude_md_has_exactly_one_issue_rule_line` passes with the new assertion and fails if ` --repo <owner/repo>` is removed from rule 10.
- T2.AC3: `tests/commands/test_issue_command.py` (its `RULE_10_LINE` sentence pins the `/sc:issue` text, not the `gh` command) and `test_no_file_still_says_rule_10_is_unchanged` still pass.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- Edit only files under `src/superclaude/` and `tests/`, plus one line in `CHANGELOG.md`. Run `make sync-dev` after editing and never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- The new core files must stay repository-neutral: `src/superclaude/core/ISSUE-TIERS.md` and `src/superclaude/core/ISSUE-FULL.md` name no repository, no `src/superclaude/`, no `/home/` and no "clickup" (`test_tiers_file_is_shipped_installed_and_names_no_forbidden_text` and the forbidden-text tests enforce this). Use the placeholder `<owner/repo>`, never a real repository name.
- Do not change the feature templates (`issue-feature-simple.md`, `issue-feature-complex.md`), the L5 line of `ISSUE-FULL.md`, or the existing pinned substrings `gh issue comment <number> --body-file <the cards copy>` and `--title "<title>" --body-file <the copy>`.
- Rule 10 in `src/superclaude/core/CLAUDE.md` stays exactly one line.
Start sha: 94f81433993818a91ce9239916f78962f2be68da
Diff against the start snapshot: 
diff --git a/src/superclaude/core/CLAUDE.md b/src/superclaude/core/CLAUDE.md
index f47574f89..bb8d71ce9 100644
--- a/src/superclaude/core/CLAUDE.md
+++ b/src/superclaude/core/CLAUDE.md
@@ -40,7 +40,7 @@ The Flag column is advisory: these are hints Claude may honour, not options ever
 7. **Scope discipline** — build exactly what's asked; no speculative additions
 8. **Auggie first** — call `mcp__litellm__augment_code-augment_code_search` (else `mcp__auggie__codebase-retrieval`) before significant edits to load relevant context
 9. **Temporal** — verify current date from env context before any date/version reasoning
-10. **Issues** — before filing a GitHub issue, pick the tier by complexity and scope, not by how many decisions it holds (`~/.claude/ISSUE-TIERS.md`: score each decision, the highest tier any one reaches wins; tier None needs no template, a sentence in the issue is enough), then copy the matching template (Lite: `~/.claude/ISSUE-HANDOFF.md` for work handed to another person or agent, `~/.claude/ISSUE-BACKLOG.md` for parked work; Standard: `~/.claude/ISSUE-STANDARD.md`; Full: `~/.claude/ISSUE-FULL.md`) to a temporary file, fill every section in the copy, then run `gh issue create --title "<title>" --body-file <the copy>`; never edit the installed template
+10. **Issues** — before filing a GitHub issue, pick the tier by complexity and scope, not by how many decisions it holds (`~/.claude/ISSUE-TIERS.md`: score each decision, the highest tier any one reaches wins; tier None needs no template, a sentence in the issue is enough), then copy the matching template (Lite: `~/.claude/ISSUE-HANDOFF.md` for work handed to another person or agent, `~/.claude/ISSUE-BACKLOG.md` for parked work; Standard: `~/.claude/ISSUE-STANDARD.md`; Full: `~/.claude/ISSUE-FULL.md`) to a temporary file, fill every section in the copy, then run `gh issue create --title "<title>" --body-file <the copy> --repo <owner/repo>`; never edit the installed template
 11. **Research routing** — documentation for a library, framework, SDK or CLI: call `context7` first; current online information: call `tavily` first, and extract a likely answer's page before searching more. Before delegating a research question, check the delegate's tools include the needed server; if not, run the lookup directly instead of handing it off. Native web tools and local code search stay valid fallbacks when a server is missing, erroring or out of scope
 
 ### Orca session launches

diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index 612751705..e80ecf18b 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -288,6 +288,8 @@ def test_claude_md_has_exactly_one_issue_rule_line():
     assert rule.startswith("10. **Issues**")
     assert all_lines[hits[0] - 1].startswith("9. **Temporal**")
     assert '--title "<title>" --body-file <the copy>' in rule
+    # Review finding of PR 1032: name the repository, so a fork checkout never picks the parent.
+    assert '--title "<title>" --body-file <the copy> --repo <owner/repo>`' in rule
     assert "never edit the installed template" in rule
     assert "fill every section" in rule
     handoff, backlog = "~/.claude/ISSUE-HANDOFF.md", "~/.claude/ISSUE-BACKLOG.md"

diff --git a/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t2-tests.log b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t2-tests.log
new file mode 100644
index 000000000..1cc4a0abc
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t2-tests.log
@@ -0,0 +1,15 @@
+== edited file
+......................                                                   [100%]
+
+============================== 84 passed in 0.61s ==============================
+== rule 10 is one line
+1
+== mutation: --repo removed from rule 10
+=========================== short test summary info ============================
+FAILED tests/cli/test_issue_body_templates.py::test_claude_md_has_exactly_one_issue_rule_line
+======================= 1 failed, 26 deselected in 0.55s =======================
+restored-identical
+
+============================== 84 passed in 0.66s ==============================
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
