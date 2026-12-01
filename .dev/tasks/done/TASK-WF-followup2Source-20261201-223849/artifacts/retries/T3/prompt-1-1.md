eff370fddfa158ed72e094ff0b2f60f416fcae2c
Review one task for spec compliance.

Task brief: ## Task 3: Extend the follow-up changelog bullet and run the related checks

Depends on: Task 2

In `CHANGELOG.md` under `## [Unreleased]`, in the existing bullet that starts "Follow-up fixes after review of that change" and ends with `Refs #921`, add before `Refs #921` the sentence "The default simple-bug chain row now plans the same way." Change no other line of `CHANGELOG.md`.

Acceptance criteria:
- T3.AC1: `CHANGELOG.md` differs from the file at the start of this task in exactly that one bullet, which still ends with `Refs #921` and now holds the new sentence.
- T3.AC2: `uv run pytest tests/cli/test_issue_body_templates.py tests/skills/test_issue_protocol.py tests/skills/test_issue_worker_agents.py tests/commands/test_issue_command.py tests/docs -q` passes.
- T3.AC3: `make verify-sync` reports in sync and `make lint` reports no errors.
- T3.AC4: The tracked files changed by this plan are only `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `docs/designs/sc-issue-command.md`, `tests/skills/test_issue_protocol.py` and `CHANGELOG.md`.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- Edit only `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `docs/designs/sc-issue-command.md`, `tests/skills/test_issue_protocol.py` and `CHANGELOG.md`; run `make sync-dev` after editing; never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- No row of the chain table may contain both `--depth quick` and `--fix`.
- Leave the `Bug, medium` and `Bug, complex` rows, the feature rows and the stage chains unchanged.
- Leave `tests/skills/test_issue_worker_agents.py:464` alone unless it fails: it holds a parser-probe string, not a pin on the row.
Start sha: eff370fddfa158ed72e094ff0b2f60f416fcae2c
Diff against the start snapshot: 
diff --git a/CHANGELOG.md b/CHANGELOG.md
index b55a3d084..a3c0f1690 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -9,7 +9,7 @@ All notable changes to IronClaude are documented in this file.
 - Rule 10 of the distributed `CLAUDE.md` now picks the issue template by tier, not by a count of decisions. The new core file `ISSUE-TIERS.md` carries the seven factors and the tier table from `docs/reference/complexity-framework.md` (None needs no template). Lite is `ISSUE-HANDOFF.md` or `ISSUE-BACKLOG.md` (both now hold the same Lite body with a Priority line, and keep their four headings); Standard is the new `ISSUE-STANDARD.md`; Full is the new `ISSUE-FULL.md` (an issue body plus the decision-cards comment, with a fill guide that keeps "Done when" inside the first 20,000 characters). Each ends with a neutral marker line (`issue-template: lite`, `standard`, `full`, `decision-cards`) and names no repository.
 - The four `/sc:issue --create` templates are rewritten (tagged facts, a Re-check line for bugs, allowed files with a diff estimate, a stop-and-ask sentence, drawback and rollback, and a test plan whose first item fails without the change), and `refs/create.md` carries the matching Priority, Fix approach and Test plan wording. Both bug templates now start their commands with `/sc:troubleshoot`, ask for a failing test first, share a `Root Cause (from /sc:analyze)` section, add `Acceptance Criteria`, and no longer assume the repository in the Version line; the complex bug template lost its separate root-cause heading.
 - `SKILL.md`, `commands/issue.md` and the pinned sentence in `tests/commands/test_issue_command.py` now say the same new thing about rule 10. New tests pin the markers, the repository-name and watcher-marker bans, the plan block and the tier text. Nothing reads the complexity score yet (issue 923 and its consumers), and the two unknown-value phrases (`Not known yet` and `N/A: <reason>`) stay as they were.
-- Follow-up fixes after review of that change: `ISSUE-TIERS.md` now says what an area is for the Breadth factor; the `gh issue create` and `gh issue comment` commands in `ISSUE-TIERS.md` and in rule 10 now end with `--repo <owner/repo>`; the L2 sync and L4 lint gates and the guardrails clause of `ISSUE-FULL.md` are placeholders with a `N/A` option instead of this repository's `make` targets; and both bug templates now run `/sc:troubleshoot ... --fix` and pass the printed plan path to `/sc:implement`. Refs #921
+- Follow-up fixes after review of that change: `ISSUE-TIERS.md` now says what an area is for the Breadth factor; the `gh issue create` and `gh issue comment` commands in `ISSUE-TIERS.md` and in rule 10 now end with `--repo <owner/repo>`; the L2 sync and L4 lint gates and the guardrails clause of `ISSUE-FULL.md` are placeholders with a `N/A` option instead of this repository's `make` targets; and both bug templates now run `/sc:troubleshoot ... --fix` and pass the printed plan path to `/sc:implement`. The default simple-bug chain row now plans the same way. Refs #921
 
 ### ccsession: agent requests are served outside the role tier limit (#932)
 

diff --git a/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t3-checks.log b/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t3-checks.log
new file mode 100644
index 000000000..1a014e3e5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followup2Source-20261201-223849/artifacts/t3-checks.log
@@ -0,0 +1,37 @@
+== changelog diff against the start of this plan
+@@ -12 +12 @@ All notable changes to Iro
+== the bullet still ends with Refs #921
+1
+1
+== pytest
+tests/docs/test_tavily_doc_alignment.py .....                            [100%]
+
+============================= 595 passed in 2.30s ==============================
+== make sync-dev then verify-sync
+
+✅ All components in sync.
+== make lint
+Running linter...
+uv run ruff check .
+All checks passed!
+== diff stat against origin/integration
+ .../source.md                                      |  45 +++++++
+ CHANGELOG.md                                       |   1 +
+ docs/designs/sc-issue-command.md                   |   5 +-
+ src/superclaude/core/CLAUDE.md                     |   2 +-
+ src/superclaude/core/ISSUE-FULL.md                 |   6 +-
+ src/superclaude/core/ISSUE-TIERS.md                |   4 +-
+ .../skills/sc-issue-protocol/refs/chains.md        |   4 +-
+ .../templates/issue-bug-complex.md                 |   2 +-
+ .../templates/issue-bug-simple.md                  |   2 +-
+ tests/cli/test_issue_body_templates.py             |  42 ++++++
+ tests/skills/test_issue_protocol.py                |  22 ++++
+ 37 files changed, 1240 insertions(+), 12 deletions(-)
+== untracked outside .dev
+none
+== tracked files changed by this plan (diff against HEAD)
+ CHANGELOG.md                                            |  2 +-
+ docs/designs/sc-issue-command.md                        |  5 +++--
+ src/superclaude/skills/sc-issue-protocol/refs/chains.md |  4 ++--
+ tests/skills/test_issue_protocol.py                     | 11 +++++++++++
+ 4 files changed, 17 insertions(+), 5 deletions(-)


Codegraph context: index_state: fresh; checked_at: 2026-12-01T22:40:23Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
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
