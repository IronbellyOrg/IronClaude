f7aae43e67c1cf9fe2267a20f5890ccbd6da0a0c
Review one task for spec compliance.

Task brief: 
## Task 3: Replace the old prefixes in the root instructions, the contributing guide, the shared rules and the documentation index

Depends on: Task 2

Covers: REQ-1418002

Edit these files:

- `CLAUDE.md`, two lines only, both above the pinned worktree section. Line 128 becomes: ``**Branch structure** (roles in `.github/branch-roles.conf`): release `master` ← development `integration` ← work branches (`<login>/issue-<N>[-<words>]`)`` (15 bytes more than today). Line 132 becomes the first workflow step with the text `Work on the branch that came with your Orca worktree (see **Names** below)` after its number (4 bytes more than today). The file then has 18804 bytes, under the cap of 18846. The pointer to the guide section that the agreement test needs is already in the file at line 155, which is not edited.
- `docs/developer-guide/contributing-code.md` lines 182, 188, 208 and 214: replace `feature/<your-change>` and `feature/your-feature-name` by a name of the rule's form (for example `<login>/issue-<N>-<words>`), and add one sentence with a link to `../../src/superclaude/core/HOW-WE-WORK.md`, section "Worktrees and branches".
- `docs/developer-guide/documentation-index.md` line 55: replace "Work lands on `feature/*`, `fix/*` and `docs/*` branches cut from the development branch (... which still describes the two-branch flow `master` <- `integration` <- `feature/*`)" by a statement that work lands on branches named as the guide section "Worktrees and branches" of `HOW-WE-WORK.md` says, cut from the development branch; leave the rest of the paragraph as it is.
- `src/superclaude/core/RULES.md` line 184 and the same line of `plugins/superclaude/core/RULES.md`: the Right example no longer uses `feature/auth`; it shows a work branch named by the project's rule and names `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", as the rule where the project states none. Both files get the identical new line.

Acceptance criteria:
- None of the four files prescribes `feature/`, `fix/` or `docs/` as a branch prefix; each contains `HOW-WE-WORK.md` and `Worktrees and branches`.
- `git diff -- CLAUDE.md` shows lines 128 and 132 only, and `wc -c CLAUDE.md` prints at most 18846.
- `uv run pytest tests/core/test_claude_md_worktree_rule.py tests/core/test_project_claude_md_absolute_rules.py -q` passes with no test changed.
- Line 184 of `src/superclaude/core/RULES.md` and of `plugins/superclaude/core/RULES.md` are identical, and no other line of either file changed.
- `RULES.md` names the guide by `~/.claude/HOW-WE-WORK.md` and holds no `src/superclaude` path.
- Start state: none, reads no runtime id at start: CLAUDE.md:128

AC ids: the bullets under "Acceptance criteria:" are T3.AC1, T3.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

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

Start sha: f7aae43e67c1cf9fe2267a20f5890ccbd6da0a0c
Diff against the start snapshot: 
diff --git a/CLAUDE.md b/CLAUDE.md
index 7d2f6558a..f5b5f1ffa 100644
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -125,11 +125,11 @@ A plugin that makes an eval workspace beside the skill (for example `skill-creat
 
 ## 🌿 Git Workflow
 
-**Branch structure** (roles in `.github/branch-roles.conf`): release `master` ← development `integration` ← `feature/*`, `fix/*`, `docs/*`
+**Branch structure** (roles in `.github/branch-roles.conf`): release `master` ← development `integration` ← work branches (`<login>/issue-<N>[-<words>]`)
 
 **Standard workflow**:
 
-1. Create branch from development: `git checkout -b feature/your-feature`
+1. Work on the branch that came with your Orca worktree (see **Names** below)
 2. Develop with tests: `uv run pytest`
 3. Commit: `git commit -m "feat: description"` (conventional commits)
 4. Merge to development after 1 approval (`docs/developer-guide/branch-protection.md`) → validate. Release: a person merges development to release by PR (merge commit), tags it, merges release back by PR (`docs/developer-guide/release-procedure.md`)
diff --git a/docs/developer-guide/contributing-code.md b/docs/developer-guide/contributing-code.md
index effc25d66..515d42454 100644
--- a/docs/developer-guide/contributing-code.md
+++ b/docs/developer-guide/contributing-code.md
@@ -179,13 +179,14 @@ Core philosophy and approach
    # Work on a branch of the IronClaude repository:
    git clone https://github.com/IronbellyOrg/IronClaude
    cd IronClaude
-   git checkout -b feature/<your-change>
    ```
 
 2. **Create Feature Branch:**
 
+   Name the branch as [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches", says.
+
    ```bash
-   git checkout -b feature/your-feature-name
+   git checkout -b <login>/issue-<N>-<words>
    # Edit the source of truth under src/superclaude/ (never the .claude/ dev copies)
    # Copy skills, agents, commands, hooks, templates and output styles into .claude/ for local testing
    # (it stops when src/superclaude/output-styles/pragmatic-helper.md is out of date; regenerate it with
@@ -205,13 +206,13 @@ Core philosophy and approach
    Follow workflow 3.11 in [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md): push only after approval, then open the PR with `/sc:pr-submit --monitor 3`. Fallback when `/sc:pr-submit` cannot run: `gh pr create --repo IronbellyOrg/IronClaude`.
 
    ```bash
-   git push origin feature/your-feature-name
+   git push origin <login>/issue-<N>-<words>
    ```
 
    Then, in Claude Code:
 
    ```text
-   /sc:pr-submit --monitor 3 --head feature/your-feature-name --title "..." --body "..."
+   /sc:pr-submit --monitor 3 --head <login>/issue-<N>-<words> --title "..." --body "..."
    ```
 
    A pull request into the release, staging or development branch (`master`, `staging`, `integration`; the roles are named in `.github/branch-roles.conf`, and the staging branch was not on origin at tag `v6.4.0`) needs one approving review before it can merge. You cannot approve your own pull request, so ask a second person with write access; a push after the approval voids it, so push your fixes before you ask. A change to `.github/issue-watch-approvers/` or `.github/CODEOWNERS` needs the code owner's review. See [Branch Protection](branch-protection.md).
diff --git a/docs/developer-guide/documentation-index.md b/docs/developer-guide/documentation-index.md
index 23a67e199..e246e83c9 100644
--- a/docs/developer-guide/documentation-index.md
+++ b/docs/developer-guide/documentation-index.md
@@ -52,7 +52,7 @@ This index provides comprehensive access to all SuperClaude Framework developmen
 
 **Status**: This file was copied from another project and is not IronClaude's process. Its branches, environments and links belong to that project. It is kept until it is rewritten for IronClaude or deleted. Do not follow it.
 
-For IronClaude, the branch model has three roles named in `.github/branch-roles.conf`: development (`integration`), staging (`staging`, the release candidate) and release (`master`). Work lands on `feature/*`, `fix/*` and `docs/*` branches cut from the development branch (repository `CLAUDE.md`, Git Workflow, which still describes the two-branch flow `master` ← `integration` ← `feature/*`). The staging branch is created by the owner run sheet in [Branch Protection](branch-protection.md#set-up-the-staging-branch); it was not on origin at tag `v6.4.0` (`git ls-remote --heads origin staging` printed nothing when this page was re-read), and v6.4.0 itself was cut from `integration` to `master`. Every pull request goes to the fork `IronbellyOrg/IronClaude`, and releases follow the [Release Procedure](release-procedure.md).
+For IronClaude, the branch model has three roles named in `.github/branch-roles.conf`: development (`integration`), staging (`staging`, the release candidate) and release (`master`). Work lands on branches named as the section "Worktrees and branches" of [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md) says, cut from the development branch. The staging branch is created by the owner run sheet in [Branch Protection](branch-protection.md#set-up-the-staging-branch); it was not on origin at tag `v6.4.0` (`git ls-remote --heads origin staging` printed nothing when this page was re-read), and v6.4.0 itself was cut from `integration` to `master`. Every pull request goes to the fork `IronbellyOrg/IronClaude`, and releases follow the [Release Procedure](release-procedure.md).
 
 ### 🏗️ [Context Architecture Guide](technical-architecture.md)
 
diff --git a/plugins/superclaude/core/RULES.md b/plugins/superclaude/core/RULES.md
index 51deb0772..adebe5432 100644
--- a/plugins/superclaude/core/RULES.md
+++ b/plugins/superclaude/core/RULES.md
@@ -181,7 +181,7 @@ Actionable rules for enhanced Claude Code framework operation.
 - **Clean History**: Use descriptive commit messages, avoid "fix", "update", "changes"
 - **Non-Destructive Workflow**: Always preserve ability to rollback changes
 
-✅ **Right**: `git checkout -b feature/auth` → work → commit → PR  
+✅ **Right**: a work branch named by the project's own rule (where it states none: `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches") → work → commit → PR  
 ❌ **Wrong**: Work directly on main/master branch  
 **Detection**: `git branch` should show feature branch, not main/master
 
diff --git a/src/superclaude/core/RULES.md b/src/superclaude/core/RULES.md
index 51deb0772..adebe5432 100644
--- a/src/superclaude/core/RULES.md
+++ b/src/superclaude/core/RULES.md
@@ -181,7 +181,7 @@ Actionable rules for enhanced Claude Code framework operation.
 - **Clean History**: Use descriptive commit messages, avoid "fix", "update", "changes"
 - **Non-Destructive Workflow**: Always preserve ability to rollback changes
 
-✅ **Right**: `git checkout -b feature/auth` → work → commit → PR  
+✅ **Right**: a work branch named by the project's own rule (where it states none: `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches") → work → commit → PR  
 ❌ **Wrong**: Work directly on main/master branch  
 **Detection**: `git branch` should show feature branch, not main/master

Implementer check output (verify it yourself): `wc -c CLAUDE.md` printed 18804; `uv run pytest tests/core/test_claude_md_worktree_rule.py tests/core/test_project_claude_md_absolute_rules.py -q` printed `48 passed`.

Codegraph context
index_state: fresh
checked_at: 2026-12-26T02:13:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changed Markdown only, which the index does not hold, and no symbol definition changed.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/developer-guide/contributing-code.md b/docs/developer-guide/contributing-code.md
index 08c2a758a..515d42454 100644
--- a/docs/developer-guide/contributing-code.md
+++ b/docs/developer-guide/contributing-code.md
@@ -179,13 +179,12 @@ Core philosophy and approach
    # Work on a branch of the IronClaude repository:
    git clone https://github.com/IronbellyOrg/IronClaude
    cd IronClaude
-   git checkout -b <login>/issue-<N>-<words>
    ```
 
-   Name the branch as [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches", says.
-
 2. **Create Feature Branch:**
 
+   Name the branch as [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches", says.
+
    ```bash
    git checkout -b <login>/issue-<N>-<words>
    # Edit the source of truth under src/superclaude/ (never the .claude/ dev copies)

Earlier blocking findings of this start (empty on the first review): 
F3.1 sev=blocking trigger=B2 ac=scope at=docs/developer-guide/contributing-code.md:190 anchor=docs/developer-guide/contributing-code.md:182 chk=n,y,n,n family=duplicate-branch-create fix=delete the `git checkout -b <login>/issue-<N>-<words>` line from the step 2 block (step 1 already creates and switches to that branch), or delete it from step 1 and keep step 2's first=A1 origin=new: Step 1 and step 2 now run the same `git checkout -b` command with the same name. Someone following the guide in order gets "a branch named ... already exists" at step 2, so the "Create Feature Branch" command creates nothing. Before this change the two steps used different names (`feature/<your-change>` and `feature/your-feature-name`), so this change introduced the failure.

Saved-probe re-check hit locations (may be empty): docs/developer-guide/contributing-code.md lines 186, 189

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
