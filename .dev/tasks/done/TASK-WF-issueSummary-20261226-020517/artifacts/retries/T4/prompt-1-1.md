4c23d96df91b094302b35701ed38a2e9f800e6a9
Review one task for spec compliance.

Task brief: 
## Task 4: Mark the Git standards guide as not used in this repository

Depends on: Task 2

Covers: REQ-1418002

Edit only `docs/developer-guide/git-standards-protocols.md`. The document describes another project's scheme (frontmatter id `GFXAI-GIT-STANDARDS-PROTOCOLS`; release-prefixed `feature/`, `bugfix/`, `docs/` and `hotfix/` names at lines 96, 229-256 and 272). Do not rewrite it. Add a clearly visible note directly under the first heading (line 50) and the same short note directly under the heading "### Branch Types and Naming" (line 229): the branch naming scheme on this page is not used in IronClaude; work branches here are named as `HOW-WE-WORK.md`, section "Worktrees and branches" says (link `../../src/superclaude/core/HOW-WE-WORK.md`).

Acceptance criteria:
- A reader who opens the page, or jumps straight to the naming table, sees before any naming example that the scheme is not used here and where the rule in force is.
- The file contains `HOW-WE-WORK.md` and `Worktrees and branches`; the only changed lines are the two added notes (frontmatter, tables and examples are untouched).

AC ids: the bullets under "Acceptance criteria:" are T4.AC1, T4.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

Global constraints: 
- One plan, one pull request, as small as the issue allows. Instruction text, documentation and tests only: no new runtime validator, no script change, no change to `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `scripts/worktree_cleanup.py`, `src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh` or anything under `src/superclaude/skills/sc-release-pipeline-protocol/`.
- No refusal anywhere for a naming mismatch: a name that breaks the rule gets a warning only, with no automatic rename and no extra approval step. Existing refusals (protected name, existing name, unsafe characters, head binding) stay word for word.
- The guide section is at 499 of the 500 words that `tests/core/test_how_we_work_worktree_policy.py` allows. Room is made by the wording trims Task 2 lists; never raise the limit, and keep every phrase of `_KEY_PHRASES` exactly once in the section.
- Never weaken or delete an existing assertion to get a pass. If a test that pins existing wording cannot pass with the new text, stop and report it. The one written exception is in Task 7: the whole-file checksum of the launch-prompt template in `tests/skills/test_issue_protocol.py` is refreshed, because any added sentence changes it; nothing else of that test changes.
- `CLAUDE.md`: only lines 128 and 132 change. No line of the section "### Parallel Development with Git Worktrees" (it starts at line 139 and holds the **Names** bullet at line 155) changes, because `tests/core/test_project_claude_md_absolute_rules.py` pins that section with a checksum that only the owner of issue 769 may refresh. The same test caps the file at 18846 bytes; it is 18785 bytes today.
- That **Names** bullet of `CLAUDE.md` says "Two exceptions, as in the guide". To keep it true, the guide's new list of other branch kinds is headed "Also allowed as named", never "exceptions", and the word "exception" is not added to the guide section. Other files call such a name an exception to the work-branch form and say that the guide section lists it under "Also allowed as named".
- Plugin copies are updated in the same task as their source, byte for byte: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `plugins/superclaude/commands/git.md`, `plugins/superclaude/skills/sc-git-protocol/refs/branch.md`, `plugins/superclaude/core/RULES.md`.
- Never hand-edit or stage anything under `.claude/`; development copies are refreshed only with `make sync-dev`.
- Installed primitives (files under `src/superclaude/commands`, `skills`, `core`) name the guide by its installed path `~/.claude/HOW-WE-WORK.md`, never by a `src/superclaude/...` path. `CLAUDE.md` and files under `docs/` may keep the repository path.
- The pointer, wherever a task adds one, contains both the file name `HOW-WE-WORK.md` and the section name `Worktrees and branches`; the agreement test of Task 1 looks for exactly these two strings in each listed file.
- Decisions already taken by the coordinator (recorded in `.dev/issues/1418/decisions.md`): other projects use their own branch naming rule first and the guide's rule only where they state none; work with no issue is named `<login>/<words>` under the same limits; `auto/upstream/...` is listed in as few words as possible; `release-prep-<date>-<time>`, `post-release-vX.Y.Z` and `promote-<sha7>` are listed and the tools that create them are not changed; a child worktree keeps the name the tool generates, listed with no invented form; the one line of `docs/developer-guide/documentation-index.md` that states the old prefixes is corrected although the issue's file list does not name it.
- Create no GitHub issue, post nothing and rename no existing branch. Follow-ups are written into the pull request text by the session that submits, not by a task. That session also writes two statements into the pull request text: nothing in this repository creates an `auto/upstream/...` branch today; `docs/developer-guide/documentation-index.md` is a file outside the issue's list (review finding F7).
- While building, run only the test files a task names. Three checks sit outside the tasks, each with a named owner: the full test run, `make lint` and the formatting check `scripts/ruff.sh format --check src/ tests/` (the command of `.github/workflows/test.yml`) are run by the submitting session in its regression gate before the commit; the review of the whole diff is the final independent review that `/sc:implement` runs after the last task.

Start sha: 4c23d96df91b094302b35701ed38a2e9f800e6a9
Diff against the start snapshot: 
diff --git a/docs/developer-guide/git-standards-protocols.md b/docs/developer-guide/git-standards-protocols.md
index 9b6ed3afc..c0831378f 100644
--- a/docs/developer-guide/git-standards-protocols.md
+++ b/docs/developer-guide/git-standards-protocols.md
@@ -49,6 +49,8 @@ task_type: "static"
 
 ## Git Standards and Repository Protocols
 
+> **Not used in IronClaude:** the branch naming scheme on this page is not used in IronClaude. Work branches here are named as [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches", says.
+
 ← Back to [10_development_process.md](../10_development_process.md)
 
 > **WHAT:** Comprehensive Git workflow, branching strategy, PR standards, commit conventions, code review checklist, release process, and hotfix procedures for the GFxAI project. This document consolidates what was previously `development-workflow.md` with comprehensive GitHub repository protocols.
@@ -228,6 +230,8 @@ flowchart TD
 
 ### Branch Types and Naming
 
+> **Not used in IronClaude:** the branch naming scheme on this page is not used in IronClaude. Work branches here are named as [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches", says.
+
 | Branch Type | Naming Pattern | Purpose | Lifetime |
 |-------------|----------------|---------|----------|
 | Main | `main` | Production-ready code | Permanent |

Codegraph context
index_state: fresh
checked_at: 2026-12-26T02:13:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changed no symbol definition that code outside its own diff depends on (Markdown is not in the index; new test functions have no callers).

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
