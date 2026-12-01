b2f27a95a4b8527f5c184ce0211be5049620967b
Review one task for spec compliance.

Task brief: ## Task 10: Update the docs and the changelog

Depends on: Task 9

In `docs/developer-guide/technical-architecture.md` (around lines 34 and 35) add the new core files to the file list; in `docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md` edit only lines that state current behaviour ("four headings each" near lines 22, 61, 291 and 317), or leave the file as release history and say so in the ledger; add one `CHANGELOG.md` entry for the three-tier issue template family, rule 10 by tier, the four rewritten `/sc:issue` templates and the five bug-template gaps; optionally fix the stale "NOT posted" heading and sentence in `docs/reference/complexity-framework.md` (around lines 356 to 358) with a one-line edit.

Acceptance criteria:
- T10.AC1: `docs/developer-guide/technical-architecture.md` lists `ISSUE-STANDARD.md`, `ISSUE-FULL.md` and `ISSUE-TIERS.md` next to the two stubs.
- T10.AC2: `CHANGELOG.md` has one new entry under the unreleased section naming the issue number 921.
- T10.AC3: Grep for "four headings" in the files edited by this task finds only statements that are still true (the Lite stubs do have four headings).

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
Start sha: b2f27a95a4b8527f5c184ce0211be5049620967b
Diff against the start snapshot: 
diff --git a/docs/developer-guide/technical-architecture.md b/docs/developer-guide/technical-architecture.md
index a4f986c4a..a47709df4 100644
--- a/docs/developer-guide/technical-architecture.md
+++ b/docs/developer-guide/technical-architecture.md
@@ -31,13 +31,16 @@ The lists below give counts rather than every file name. Run `superclaude instal
 ├── RULES.md                        # Behavioral rules, read by skills
 ├── PRINCIPLES.md                   # Engineering principles, read by skills
 ├── CODEGRAPH.md                    # Codegraph usage guide, read by skills and agents (5.0.0)
-├── ISSUE-HANDOFF.md                # Issue template for work handed to someone else (5.0.0)
-├── ISSUE-BACKLOG.md                # Issue template for parked work (5.0.0)
+├── ISSUE-HANDOFF.md                # Lite issue template for work handed to someone else (5.0.0)
+├── ISSUE-BACKLOG.md                # Lite issue template for parked work (5.0.0)
+├── ISSUE-STANDARD.md               # Standard issue template: a table row per decision
+├── ISSUE-FULL.md                   # Full issue template: a body plus one card per decision
+├── ISSUE-TIERS.md                  # The tier rule that tells rule 10 which of the three templates to copy
 ├── RESEARCH_CONFIG.md              # Deep-research configuration
 ├── BUSINESS_SYMBOLS.md             # Business-panel symbols
 ├── BUSINESS_PANEL_EXAMPLES.md      # Business-panel examples
 ├── WORKER-CONTRACT.md              # Rules for running /sc: commands as Orca workers (read by commands and skills)
-│                                   # (12 core files in all)
+│                                   # (15 core files in all)
 ├── agents/                         # 48 agent files, e.g. backend-architect.md,
 │                                   # pm-agent.md, rf-qa.md, technical-writer.md,
 │                                   # issue-worker-t1.md (spawned by /sc:issue)

diff --git a/CHANGELOG.md b/CHANGELOG.md
index edff14451..bf4f6238e 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,12 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Issue templates: three tiers by complexity, rule 10 picks the tier, and four rewritten `/sc:issue` templates (issue 921)
+
+- Rule 10 of the distributed `CLAUDE.md` now picks the issue template by tier, not by a count of decisions. The new core file `ISSUE-TIERS.md` carries the seven factors and the tier table from `docs/reference/complexity-framework.md` (None needs no template). Lite is `ISSUE-HANDOFF.md` or `ISSUE-BACKLOG.md` (both now hold the same Lite body with a Priority line, and keep their four headings); Standard is the new `ISSUE-STANDARD.md`; Full is the new `ISSUE-FULL.md` (an issue body plus the decision-cards comment, with a fill guide that keeps "Done when" inside the first 20,000 characters). Each ends with a neutral marker line (`issue-template: lite`, `standard`, `full`, `decision-cards`) and names no repository.
+- The four `/sc:issue --create` templates are rewritten (tagged facts, a Re-check line for bugs, allowed files with a diff estimate, a stop-and-ask sentence, drawback and rollback, and a test plan whose first item fails without the change), and `refs/create.md` carries the matching Priority, Fix approach and Test plan wording. Both bug templates now start their commands with `/sc:troubleshoot`, ask for a failing test first, share a `Root Cause (from /sc:analyze)` section, add `Acceptance Criteria`, and no longer assume the repository in the Version line; the complex bug template lost its separate root-cause heading.
+- `SKILL.md`, `commands/issue.md` and the pinned sentence in `tests/commands/test_issue_command.py` now say the same new thing about rule 10. New tests pin the markers, the repository-name and watcher-marker bans, the plan block and the tier text. Nothing reads the complexity score yet (issue 923 and its consumers), and the two unknown-value phrases (`Not known yet` and `N/A: <reason>`) stay as they were.
+
 ### ccsession: agent requests are served outside the role tier limit (#932)
 
 - The shim now serves a request made for an agent (Claude Code marks every agent request with the header `x-claude-code-agent-id`) from any defined tier or named model, whatever the person's Coder role, so an agent file may name a tier such as `claude-gw-tier1b` that a Member cannot pick. The person's own requests, the `/model` picker and the start tier keep the role limit and still get HTTP 400 `... is not available to ...`. The header is not authentication: a person can also send it, which adds no exposure beyond an agent file naming the tier. The tier lists in `MODEL-TIERS.md` now give the Member tiers as 2, 2b, 3 and 4. The shim writes one log line when it serves an agent request outside the role. An agent that names a model one of the person's own tiers lists keeps that tier's failover list; tiers outside the role are used only for a model none of the person's tiers lists.

diff --git a/docs/getting-started/upgrading.md b/docs/getting-started/upgrading.md
index 2322b5567..11c397437 100644
--- a/docs/getting-started/upgrading.md
+++ b/docs/getting-started/upgrading.md
@@ -97,7 +97,7 @@ without `pipx` it stops at that first command (exit 127). Install pipx with
 
 `superclaude install --force` runs these steps in order:
 
-1. Refreshes the framework files in `~/.claude/`: 12 core files, 35 commands,
+1. Refreshes the framework files in `~/.claude/`: 15 core files, 35 commands,
    48 agents, 35 skills, hooks, templates, rules and output styles, and merges
    its hook entries into `~/.claude/settings.json`. A command, rule,
    output-style, core, agent or template file that differs from the shipped one


Codegraph context: index_state: fresh; checked_at: 2026-12-01T20:41:30Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: these are prose docs; the 12-core-files claim also stood in docs/getting-started/upgrading.md line 100, which the orchestrator updated to 15 (src/superclaude/core now holds 15 *.md files; a current-state count made false by Tasks 6 to 8). docs/testing/v5.0.0/user/D05-routing-core-files-issue-templates.md was left as v5.0.0 release history: its four-heading claims are still true for the two Lite stubs. The optional one-line fix in docs/reference/complexity-framework.md was not made (its nearby 'Nothing is wired in yet' section would then also need an edit). tests/docs: 58 passed.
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
