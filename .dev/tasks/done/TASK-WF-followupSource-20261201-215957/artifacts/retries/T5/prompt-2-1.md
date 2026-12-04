87e59c2b8ac9020b738f64c6cbdab2a5d09d5ce0
Review one task for spec compliance.

Task brief: ## Task 5: Record the follow-up in the changelog and run the related checks

Depends on: Task 4

Add one bullet under `## [Unreleased]` in `CHANGELOG.md`, below the existing issue 921 section, describing the follow-up: area defined in `ISSUE-TIERS.md`, `--repo <owner/repo>` on the `gh issue` commands of `ISSUE-TIERS.md` and rule 10, Makefile gates in `ISSUE-FULL.md` turned into placeholders, bug templates now plan through `/sc:troubleshoot --fix`; end it with `Refs #921`. Change no other doc.

Acceptance criteria:
- T5.AC1: `CHANGELOG.md` has exactly one new bullet naming the four fixes and `Refs #921`, and no other line of `CHANGELOG.md` changes.
- T5.AC2: `uv run pytest tests/cli/test_issue_body_templates.py tests/skills/test_issue_protocol.py tests/commands/test_issue_command.py tests/docs -q` passes.
- T5.AC3: `make verify-sync` reports in sync and `make lint` reports no errors.
- T5.AC4: `git diff origin/integration --stat` lists only `CHANGELOG.md`, `src/superclaude/core/CLAUDE.md`, `src/superclaude/core/ISSUE-TIERS.md`, `src/superclaude/core/ISSUE-FULL.md`, the two bug templates, the two test files named above and files under `.dev/tasks/`.

(`./artifacts/` means `/home/coder/workspaces/worktrees/IronClaude/issue-921/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/`; repo root is `/home/coder/workspaces/worktrees/IronClaude/issue-921`.)
Global constraints: ## Constraints

- Edit only files under `src/superclaude/` and `tests/`, plus one line in `CHANGELOG.md`. Run `make sync-dev` after editing and never stage anything under `.claude/` (except `.claude/settings.json`) or `.dev/issues/`.
- The new core files must stay repository-neutral: `src/superclaude/core/ISSUE-TIERS.md` and `src/superclaude/core/ISSUE-FULL.md` name no repository, no `src/superclaude/`, no `/home/` and no "clickup" (`test_tiers_file_is_shipped_installed_and_names_no_forbidden_text` and the forbidden-text tests enforce this). Use the placeholder `<owner/repo>`, never a real repository name.
- Do not change the feature templates (`issue-feature-simple.md`, `issue-feature-complex.md`), the L5 line of `ISSUE-FULL.md`, or the existing pinned substrings `gh issue comment <number> --body-file <the cards copy>` and `--title "<title>" --body-file <the copy>`.
- Rule 10 in `src/superclaude/core/CLAUDE.md` stays exactly one line.
Start sha: 87e59c2b8ac9020b738f64c6cbdab2a5d09d5ce0
Diff against the start snapshot: 
diff --git a/CHANGELOG.md b/CHANGELOG.md
index bf4f6238e..b55a3d084 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -9,6 +9,7 @@ All notable changes to IronClaude are documented in this file.
 - Rule 10 of the distributed `CLAUDE.md` now picks the issue template by tier, not by a count of decisions. The new core file `ISSUE-TIERS.md` carries the seven factors and the tier table from `docs/reference/complexity-framework.md` (None needs no template). Lite is `ISSUE-HANDOFF.md` or `ISSUE-BACKLOG.md` (both now hold the same Lite body with a Priority line, and keep their four headings); Standard is the new `ISSUE-STANDARD.md`; Full is the new `ISSUE-FULL.md` (an issue body plus the decision-cards comment, with a fill guide that keeps "Done when" inside the first 20,000 characters). Each ends with a neutral marker line (`issue-template: lite`, `standard`, `full`, `decision-cards`) and names no repository.
 - The four `/sc:issue --create` templates are rewritten (tagged facts, a Re-check line for bugs, allowed files with a diff estimate, a stop-and-ask sentence, drawback and rollback, and a test plan whose first item fails without the change), and `refs/create.md` carries the matching Priority, Fix approach and Test plan wording. Both bug templates now start their commands with `/sc:troubleshoot`, ask for a failing test first, share a `Root Cause (from /sc:analyze)` section, add `Acceptance Criteria`, and no longer assume the repository in the Version line; the complex bug template lost its separate root-cause heading.
 - `SKILL.md`, `commands/issue.md` and the pinned sentence in `tests/commands/test_issue_command.py` now say the same new thing about rule 10. New tests pin the markers, the repository-name and watcher-marker bans, the plan block and the tier text. Nothing reads the complexity score yet (issue 923 and its consumers), and the two unknown-value phrases (`Not known yet` and `N/A: <reason>`) stay as they were.
+- Follow-up fixes after review of that change: `ISSUE-TIERS.md` now says what an area is for the Breadth factor; the `gh issue create` and `gh issue comment` commands in `ISSUE-TIERS.md` and in rule 10 now end with `--repo <owner/repo>`; the L2 sync and L4 lint gates and the guardrails clause of `ISSUE-FULL.md` are placeholders with a `N/A` option instead of this repository's `make` targets; and both bug templates now run `/sc:troubleshoot ... --fix` and pass the printed plan path to `/sc:implement`. Refs #921
 
 ### ccsession: agent requests are served outside the role tier limit (#932)
 

diff --git a/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t5-checks.log b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t5-checks.log
new file mode 100644
index 000000000..f9f82aec7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t5-checks.log
@@ -0,0 +1,27 @@
+== pytest
+tests/docs/test_retired_docs_absent.py ..                                [ 98%]
+tests/docs/test_tavily_doc_alignment.py .....                            [100%]
+
+============================= 476 passed in 2.25s ==============================
+== make sync-dev then verify-sync
+
+✅ All components in sync.
+== make lint
+Running linter...
+uv run ruff check .
+All checks passed!
+== changelog diff
+ CHANGELOG.md | 1 +
+ 1 file changed, 1 insertion(+)
+== diff stat against origin/integration (tracked files)
+ CHANGELOG.md                                       |  1 +
+ src/superclaude/core/CLAUDE.md                     |  2 +-
+ src/superclaude/core/ISSUE-FULL.md                 |  6 ++--
+ src/superclaude/core/ISSUE-TIERS.md                |  4 +--
+ .../templates/issue-bug-complex.md                 |  2 +-
+ .../templates/issue-bug-simple.md                  |  2 +-
+ tests/cli/test_issue_body_templates.py             | 42 ++++++++++++++++++++++
+ tests/skills/test_issue_protocol.py                | 11 ++++++
+ 8 files changed, 62 insertions(+), 8 deletions(-)
+== untracked outside .dev
+none

diff --git a/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t5-checks-2.log b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t5-checks-2.log
new file mode 100644
index 000000000..370aad48c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-followupSource-20261201-215957/artifacts/t5-checks-2.log
@@ -0,0 +1,27 @@
+== pytest
+tests/docs/test_retired_docs_absent.py ..                                [ 98%]
+tests/docs/test_tavily_doc_alignment.py .....                            [100%]
+
+============================= 476 passed in 2.37s ==============================
+== make sync-dev then verify-sync
+
+✅ All components in sync.
+== make lint
+Running linter...
+uv run ruff check .
+All checks passed!
+== changelog diff
+ CHANGELOG.md | 1 +
+ 1 file changed, 1 insertion(+)
+== diff stat against origin/integration (tracked files)
+ CHANGELOG.md                                       |  1 +
+ src/superclaude/core/CLAUDE.md                     |  2 +-
+ src/superclaude/core/ISSUE-FULL.md                 |  6 ++--
+ src/superclaude/core/ISSUE-TIERS.md                |  4 +--
+ .../templates/issue-bug-complex.md                 |  2 +-
+ .../templates/issue-bug-simple.md                  |  2 +-
+ tests/cli/test_issue_body_templates.py             | 42 ++++++++++++++++++++++
+ tests/skills/test_issue_protocol.py                | 11 ++++++
+ 8 files changed, 62 insertions(+), 8 deletions(-)
+== untracked outside .dev
+none


Codegraph context: index_state: fresh; checked_at: 2026-12-01T22:02:36Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-921; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-921. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/CHANGELOG.md b/CHANGELOG.md
index b71a991b4..b55a3d084 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -9,7 +9,7 @@ All notable changes to IronClaude are documented in this file.
 - Rule 10 of the distributed `CLAUDE.md` now picks the issue template by tier, not by a count of decisions. The new core file `ISSUE-TIERS.md` carries the seven factors and the tier table from `docs/reference/complexity-framework.md` (None needs no template). Lite is `ISSUE-HANDOFF.md` or `ISSUE-BACKLOG.md` (both now hold the same Lite body with a Priority line, and keep their four headings); Standard is the new `ISSUE-STANDARD.md`; Full is the new `ISSUE-FULL.md` (an issue body plus the decision-cards comment, with a fill guide that keeps "Done when" inside the first 20,000 characters). Each ends with a neutral marker line (`issue-template: lite`, `standard`, `full`, `decision-cards`) and names no repository.
 - The four `/sc:issue --create` templates are rewritten (tagged facts, a Re-check line for bugs, allowed files with a diff estimate, a stop-and-ask sentence, drawback and rollback, and a test plan whose first item fails without the change), and `refs/create.md` carries the matching Priority, Fix approach and Test plan wording. Both bug templates now start their commands with `/sc:troubleshoot`, ask for a failing test first, share a `Root Cause (from /sc:analyze)` section, add `Acceptance Criteria`, and no longer assume the repository in the Version line; the complex bug template lost its separate root-cause heading.
 - `SKILL.md`, `commands/issue.md` and the pinned sentence in `tests/commands/test_issue_command.py` now say the same new thing about rule 10. New tests pin the markers, the repository-name and watcher-marker bans, the plan block and the tier text. Nothing reads the complexity score yet (issue 923 and its consumers), and the two unknown-value phrases (`Not known yet` and `N/A: <reason>`) stay as they were.
-- Follow-up fixes after review of that change (Refs #921): `ISSUE-TIERS.md` now says what an area is for the Breadth factor; the `gh issue create` and `gh issue comment` commands in `ISSUE-TIERS.md` and in rule 10 now end with `--repo <owner/repo>`; the L2 sync and L4 lint gates and the guardrails clause of `ISSUE-FULL.md` are placeholders with a `N/A` option instead of this repository's `make` targets; and both bug templates now run `/sc:troubleshoot ... --fix` and pass the printed plan path to `/sc:implement`.
+- Follow-up fixes after review of that change: `ISSUE-TIERS.md` now says what an area is for the Breadth factor; the `gh issue create` and `gh issue comment` commands in `ISSUE-TIERS.md` and in rule 10 now end with `--repo <owner/repo>`; the L2 sync and L4 lint gates and the guardrails clause of `ISSUE-FULL.md` are placeholders with a `N/A` option instead of this repository's `make` targets; and both bug templates now run `/sc:troubleshoot ... --fix` and pass the printed plan path to `/sc:implement`. Refs #921
 
 ### ccsession: agent requests are served outside the role tier limit (#932)
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=T5.AC1 at=CHANGELOG.md:12 anchor="end it with `Refs #921`" chk=amiss:n,false:n,harm:n,constraint:y family=changelog-ref-position fix=move `Refs #921` to the end of the bullet, for example after "...to /sc:implement." put " Refs #921." and drop it from the lead-in parenthetical covers="naming the four fixes and `Refs #921`" first=A1 origin=new: The brief tells the implementer to end the bullet with `Refs #921`. The bullet has `(Refs #921)` in its opening clause and ends at "...to `/sc:implement`." The AC wording ("naming ... `Refs #921`") is satisfied and no behaviour, number or check depends on the position, so the reviewer judged this a form-only Note; the quoted anchor is byte-present in the Task 5 body, so the parent derives blocking (quoted-constraint-breach).
Saved-probe re-check hit locations (may be empty): 12: ... pass the printed plan path to `/sc:implement`. Refs #921 (the one hit of the saved probe; the bullet now ends with it)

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
