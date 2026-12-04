e1efdb99adae266d2c42502cad98ede3bca17db4
Review one task for spec compliance.

Task brief: ## Task 9: Change rule 10, SKILL.md, commands/issue.md and RULE_10_LINE together

Depends on: Task 8

In `src/superclaude/core/CLAUDE.md` rewrite rule 10 (the single line starting "10. **Issues**", currently line 43) to pick the template by tier: tier by complexity and scope (read `~/.claude/ISSUE-TIERS.md`), none needs no template, Lite is `~/.claude/ISSUE-HANDOFF.md` for work handed to another person or agent or `~/.claude/ISSUE-BACKLOG.md` for parked work, Standard is `~/.claude/ISSUE-STANDARD.md`, Full is `~/.claude/ISSUE-FULL.md`; it keeps copy to a temporary file, "fill every section", `gh issue create --title "<title>" --body-file <the copy>` and "never edit the installed template", and stays one line. Do not add a wait for the owner's typed go to rule 10 itself (the Standard and Full files already carry it). Then change the sentence "rule 10 itself is unchanged and still governs issues filed without `/sc:issue`" to say the same new thing in all three places: `src/superclaude/skills/sc-issue-protocol/SKILL.md` (found by text, currently line 20), `src/superclaude/commands/issue.md` (currently line 21) and `RULE_10_LINE` in `tests/commands/test_issue_command.py` (lines 15 to 20), keeping one fixed wording shared by the three. Update `test_claude_md_has_exactly_one_issue_rule_line` in `tests/cli/test_issue_body_templates.py` on purpose: keep the one-line, "10. **Issues**", "9. **Temporal**" neighbour, `--title "<title>" --body-file <the copy>`, "never edit the installed template" and "fill every section" assertions, keep the handoff and backlog path checks and their order, and add assertions that the rule names the three tiers, "none" and the three new file paths.

Acceptance criteria:
- T9.AC1: `uv run pytest tests/cli/test_issue_body_templates.py tests/commands/test_issue_command.py tests/cli/test_how_we_work_install.py -q` passes, and Grep for "rule 10 itself is unchanged" over `src/` and `tests/` finds nothing.
- T9.AC2: The three copies of the sentence are identical (`tests/commands/test_issue_command.py` already compares the command and the skill with `RULE_10_LINE`).
- T9.AC3: Rule 10 is still a single line and names Lite, Standard, Full and "none".

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-issueSummary-20261201-203616/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- The "Decided for this work" section of `./source.md` is the agreed spec; nothing in it waits for an owner answer. Where the summary says Recommendation, follow it.
- The final texts of the four `/sc:issue` templates and the base texts of the new family live in comments of GitHub issue 921, not on disk. Read them with `gh issue view 921 --repo IronbellyOrg/IronClaude --json comments --jq '.comments[<n minus 1>].body'` (comment n of the thread is array index n minus 1): comments 1 to 4 are Full part 1, Full part 2, Standard and Lite (each inside a four-backtick markdown fence); comments 6 to 9 are bug simple, bug complex, feature simple and feature complex; comment 10 is the judge review (section 7 lists the changes to apply to the new family); comment 11 is the five bug gaps; comment 12 is the tier rule. This is a read-only GitHub call. Never post, edit or label anything on GitHub.
- Edit only under `src/superclaude/`, `tests/`, `docs/` and `CHANGELOG.md`. Never edit `~/.claude/`, never hand-edit or stage anything under `.claude/` (git-ignored; `make sync-dev` regenerates it), and add no plugin copy of any issue file (`tests/cli/test_issue_body_templates.py` forbids one).
- Leave untouched: the sentence at `src/superclaude/skills/sc-issue-protocol/refs/create.md:82` (pinned byte for byte by `tests/skills/test_issue_worker_agents.py:34-40` and `tests/skills/test_issue_protocol.py:837`), the template table rows of `src/superclaude/skills/sc-issue-protocol/SKILL.md`, the three `src/superclaude/agents/issue-worker-t{1,2,3}.md` files, the Priority rule set table in `refs/create.md`, and `scripts/estimate_filter.py`.
- Out of scope: any scoring script or code that reads the complexity framework (issue 923 and its consumers), unifying the two unknown-value phrases (`Not known yet` in the `/sc:issue` templates, `N/A: <reason>` in the new family), and editing worker agents.
- No new core file may name the upstream repo, the fork repo, `clickup`, or contain `<!-- sc:issue:` in any form. Repo names in the templates are placeholders such as `<owner/repo>`.
- Find lines by text, not by number: PRs 966, 967, 968 and 1017 moved lines in `SKILL.md`, `commands/issue.md`, `refs/create.md` and `docs/designs/sc-issue-command.md`.
- Run Python through `uv run` only.
Start sha: e1efdb99adae266d2c42502cad98ede3bca17db4
Diff against the start snapshot: 
diff --git a/src/superclaude/core/CLAUDE.md b/src/superclaude/core/CLAUDE.md
index c8cecf546..f47574f89 100644
--- a/src/superclaude/core/CLAUDE.md
+++ b/src/superclaude/core/CLAUDE.md
@@ -40,7 +40,7 @@ The Flag column is advisory: these are hints Claude may honour, not options ever
 7. **Scope discipline** — build exactly what's asked; no speculative additions
 8. **Auggie first** — call `mcp__litellm__augment_code-augment_code_search` (else `mcp__auggie__codebase-retrieval`) before significant edits to load relevant context
 9. **Temporal** — verify current date from env context before any date/version reasoning
-10. **Issues** — before filing a GitHub issue, copy the matching template (`~/.claude/ISSUE-HANDOFF.md` for work handed to another person or agent, `~/.claude/ISSUE-BACKLOG.md` for parked work) to a temporary file, fill every section in the copy, then run `gh issue create --title "<title>" --body-file <the copy>`; never edit the installed template
+10. **Issues** — before filing a GitHub issue, pick the tier by complexity and scope, not by how many decisions it holds (`~/.claude/ISSUE-TIERS.md`: score each decision, the highest tier any one reaches wins; tier None needs no template, a sentence in the issue is enough), then copy the matching template (Lite: `~/.claude/ISSUE-HANDOFF.md` for work handed to another person or agent, `~/.claude/ISSUE-BACKLOG.md` for parked work; Standard: `~/.claude/ISSUE-STANDARD.md`; Full: `~/.claude/ISSUE-FULL.md`) to a temporary file, fill every section in the copy, then run `gh issue create --title "<title>" --body-file <the copy>`; never edit the installed template
 11. **Research routing** — documentation for a library, framework, SDK or CLI: call `context7` first; current online information: call `tavily` first, and extract a likely answer's page before searching more. Before delegating a research question, check the delegate's tools include the needed server; if not, run the lookup directly instead of handing it off. Native web tools and local code search stay valid fallbacks when a server is missing, erroring or out of scope
 
 ### Orca session launches

diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 4a0f6b634..f4fd2e8dc 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -17,7 +17,7 @@ Two modes, chosen by the command (`~/.claude/commands/sc/issue.md`), which has a
 - **`--claim <number|url>`**: assign an existing issue of the origin repo to the current user on GitHub and, when one exists, on its ClickUp task; check whether the issue text is still accurate; write a summary cheatsheet and the next-step prompt; post two marked comments; then, unless `--pipeline none` (which creates no worktree, launches no agent and ends after the comments), create or reuse the Orca worktree `issue-<N>`, copy `.dev/issues/<N>/` into it and write one handoff record (`superclaude issue-pipeline handoff-create`) for the project's primary coordinator, which starts the one work agent there with `worker-start` at the level `--pipeline` names: `worktree` plans and waits for approval, `full` also implements without a commit or a push, `full` with `--submit` also commits, pushes a feature branch and opens a PR through `/sc:pr-submit --monitor 3`. With no `--pipeline` the claim picks `full` or `worktree` from the issue (the rule is in `refs/claim.md`, Wave 5). Nothing ever merges. With `--stage research|spec|plan|implement|debug` (the watcher's prompt carries it, one stage per Project Status; `implement` runs `/sc:implement` on the issue's existing tasklist) the first step of `next-steps.md` is that stage's command and the launch prompt names it; the work agent's last step is writing `.dev/issues/<N>/result.md` (three lines: `outcome`, `artifacts`, `pull_request`), because only the coordinator writes to an issue, a label or a Project. This skill never runs a step of `next-steps.md` itself (B2).
 - **`--create "<description>"`**: turn a description into a GitHub issue built from one of four templates, with a GitHub issue type, the Complexity issue field and a mode label, and post it. GitHub only: no ClickUp task and no self-assignment (B6).
 
-For issues filed through `/sc:issue --create`, its four templates replace the `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md` instruction of rule 10 in the distributed `CLAUDE.md`; rule 10 itself is unchanged and still governs issues filed without `/sc:issue`.
+For issues filed through `/sc:issue --create`, its four templates replace the template choice of rule 10 in the distributed `CLAUDE.md` (Lite `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md`, Standard `ISSUE-STANDARD.md`, Full `ISSUE-FULL.md`); rule 10 still picks the tier by complexity and scope (`ISSUE-TIERS.md`) and governs issues filed without `/sc:issue`.
 
 `<skill base>` below is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-issue-protocol/` when installed; the project `.claude/skills/sc-issue-protocol/` copy in a dev checkout).
 

diff --git a/src/superclaude/commands/issue.md b/src/superclaude/commands/issue.md
index 1c56f12bf..0c322b788 100644
--- a/src/superclaude/commands/issue.md
+++ b/src/superclaude/commands/issue.md
@@ -18,7 +18,7 @@ Two modes on the repository that `origin` points at:
 
 Both modes post directly to GitHub; nothing is shown for approval first. The one exception is `--create`: it stops for exactly one question only when the draft contradicts your own description, instruction or flag, when an existing issue is a Duplicate of the new one, or when one overlaps it (an Overlap), and never for added material.
 
-For issues filed through `/sc:issue --create`, its four templates replace the `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md` instruction of rule 10 in the distributed `CLAUDE.md`; rule 10 itself is unchanged and still governs issues filed without `/sc:issue`.
+For issues filed through `/sc:issue --create`, its four templates replace the template choice of rule 10 in the distributed `CLAUDE.md` (Lite `ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md`, Standard `ISSUE-STANDARD.md`, Full `ISSUE-FULL.md`); rule 10 still picks the tier by complexity and scope (`ISSUE-TIERS.md`) and governs issues filed without `/sc:issue`.
 
 ## Triggers
 

diff --git a/tests/commands/test_issue_command.py b/tests/commands/test_issue_command.py
index 572c7140c..9593c029e 100644
--- a/tests/commands/test_issue_command.py
+++ b/tests/commands/test_issue_command.py
@@ -15,8 +15,10 @@ SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol/SKILL.md"
 # Default D26, one fixed wording shared by the command file and SKILL.md (F-17).
 RULE_10_LINE = (
     "For issues filed through `/sc:issue --create`, its four templates replace the "
-    "`ISSUE-HANDOFF.md` / `ISSUE-BACKLOG.md` instruction of rule 10 in the distributed "
-    "`CLAUDE.md`; rule 10 itself is unchanged and still governs issues filed without `/sc:issue`."
+    "template choice of rule 10 in the distributed `CLAUDE.md` (Lite `ISSUE-HANDOFF.md` / "
+    "`ISSUE-BACKLOG.md`, Standard `ISSUE-STANDARD.md`, Full `ISSUE-FULL.md`); rule 10 still "
+    "picks the tier by complexity and scope (`ISSUE-TIERS.md`) and governs issues filed "
+    "without `/sc:issue`."
 )
 
 ALLOWED = {

diff --git a/tests/cli/test_issue_body_templates.py b/tests/cli/test_issue_body_templates.py
index fed384e05..f35a60a4f 100644
--- a/tests/cli/test_issue_body_templates.py
+++ b/tests/cli/test_issue_body_templates.py
@@ -255,6 +255,30 @@ def test_claude_md_has_exactly_one_issue_rule_line():
         < rule.index(backlog)
         < rule.index("parked")
     )
+    # Issue 921: the rule picks the tier by complexity and scope, and names every file.
+    assert "by complexity and scope, not by how many decisions it holds" in rule
+    assert "~/.claude/ISSUE-TIERS.md" in rule
+    assert "tier None needs no template" in rule
+    for tier, path in (
+        ("Lite", "~/.claude/ISSUE-HANDOFF.md"),
+        ("Standard", "~/.claude/ISSUE-STANDARD.md"),
+        ("Full", "~/.claude/ISSUE-FULL.md"),
+    ):
+        assert f"{tier}:" in rule and path in rule, tier
+    assert rule.index("~/.claude/ISSUE-TIERS.md") < rule.index(handoff)
+
+
+def test_no_file_still_says_rule_10_is_unchanged():
+    for path in (
+        _CLAUDE,
+        _REPO / "src/superclaude/commands/issue.md",
+        _REPO / "src/superclaude/skills/sc-issue-protocol/SKILL.md",
+        _REPO / "tests/commands/test_issue_command.py",
+    ):
+        # the phrase is built in two parts so that this test does not match itself
+        assert "rule 10 itself is " + "unchanged" not in path.read_text(
+            encoding="utf-8"
+        )
 
 
 def test_issue_command_and_skill_are_the_only_issue_primitives():


Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the dependents of rule 10 are the three copies of the sentence (SKILL.md, commands/issue.md, RULE_10_LINE) and tests/cli/test_issue_body_templates.py; a search of src and tests for the old sentence finds nothing. Test run: 421 passed for tests/cli/test_issue_body_templates.py, tests/cli/test_how_we_work_install.py, tests/commands/test_issue_command.py and tests/skills/test_issue_protocol.py.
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
