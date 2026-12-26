3311c4d104576bdbbc95890b5d788e027c68de12
Review one task for spec compliance.

Task brief: 
## Task 5: Add the naming warning to branch creation in the git skill and update the git command examples

Depends on: Task 2

Covers: REQ-1418002, REQ-1418003, REQ-1418008

Edit `src/superclaude/skills/sc-git-protocol/refs/branch.md`, `src/superclaude/commands/git.md` and `tests/skills/test_git_protocol.py`, then copy the two source files byte for byte to `plugins/superclaude/skills/sc-git-protocol/refs/branch.md` and `plugins/superclaude/commands/git.md`.

- `refs/branch.md`, section "## create": add one step after the existing-name refusal and before `git switch -c` (renumber the later steps): a naming note that is a warning and never a refusal. When the host project states its own branch naming rule (its `CLAUDE.md` or contributing guide), compare the name with that rule; when it states none, compare it with `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches" (plugin installs: `refs/HOW-WE-WORK.md` of the sc-recommend skill). On a mismatch print one line that says which rule the name breaks, then continue with the create: do not refuse, rename or ask because of the name. A branch that the host project's `.github/branch-roles.conf` names for a role (development, staging, release) gets no note; with no roles file, no name is skipped (review finding F2). The three shared checks (lines 7-9) and the two refusals of the create section (protected name, existing name) keep their wording.
- `commands/git.md` lines 83-84: the two examples use a name of the rule's full form, `clayphi/issue-289-wtrule` (the guide's own example, which the checker accepts), in place of `feature/login`.
- `tests/skills/test_git_protocol.py`: add one test that reads `refs/branch.md` and asserts that the create section holds the warning step with the words `never a refusal` and the pointer, that the step comes after the existing-name refusal and before the `git switch -c` step, and that the sentences of the protected-name refusal, the existing-name refusal and the `git check-ref-format` name check are still present.

Acceptance criteria:
- `/sc:git branch create <name>` instructions warn on a naming mismatch and state in words that the create still runs; no new refusal, rename or question was added, and the existing refusals are unchanged.
- `uv run pytest tests/skills/test_git_protocol.py tests/commands/test_routing_plugin_parity.py tests/commands/test_git_command.py -q` passes, including the new warning test and the existing plugin copy checks.
- Each plugin copy is byte-identical to its source, and neither `git.md` holds `feature/login`.
- `refs/branch.md` holds no `src/superclaude` path.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-git-protocol/refs/branch.md:7

AC ids: the bullets under "Acceptance criteria:" are T5.AC1, T5.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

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

Start sha: 3311c4d104576bdbbc95890b5d788e027c68de12
Diff against the start snapshot: 
diff --git a/plugins/superclaude/commands/git.md b/plugins/superclaude/commands/git.md
index 98995c6f2..36115ba32 100644
--- a/plugins/superclaude/commands/git.md
+++ b/plugins/superclaude/commands/git.md
@@ -80,8 +80,8 @@ The full behavioral specification is in `~/.claude/skills/sc-git-protocol/SKILL.
 /sc:git add src/app.py tests/test_app.py
 /sc:git commit src/app.py --message "fix: handle empty input"
 /sc:git commit --smart-commit
-/sc:git branch create feature/login
-/sc:git branch switch feature/login
+/sc:git branch create clayphi/issue-289-wtrule
+/sc:git branch switch clayphi/issue-289-wtrule
 /sc:git submodule status
 /sc:git submodule update libs/core --url libs/core=https://example.com/libs/core.git
 /sc:git submodule commit-pointer libs/core --smart-commit
diff --git a/plugins/superclaude/skills/sc-git-protocol/refs/branch.md b/plugins/superclaude/skills/sc-git-protocol/refs/branch.md
index 42d57a03c..e2f172e17 100644
--- a/plugins/superclaude/skills/sc-git-protocol/refs/branch.md
+++ b/plugins/superclaude/skills/sc-git-protocol/refs/branch.md
@@ -14,9 +14,10 @@ No snapshot pin is taken: `create` leaves the work tree as it is, and `switch` o
 
 1. Refuse `protected-branch` when the name equals a name in `PROTECTED_BRANCHES` (the list in `safety.md`), or the default branch that `git symbolic-ref --short refs/remotes/origin/HEAD` names once its leading `origin/` is removed. When that ref is not set, the fixed names still apply.
 2. Refuse in words, "the branch name already exists", when `git show-ref --verify --quiet 'refs/heads/<name>'` exits 0. The existing branch is not touched.
-3. Run `git switch -c '<name>'`. The new branch starts at the current HEAD; say which sha that is.
-4. Read back with `git branch --show-current` (it must print the name) and `git rev-parse HEAD` (it must equal the sha before the call).
-5. Report as `SKILL.md` says: the checks, the argv as run, the result, HEAD before and after (the same sha), the index and work tree unchanged. Undo advice, printed and never run: `git switch '<previous branch>'` returns to where you were; the new branch stays.
+3. **Naming note: a warning, never a refusal.** When the host project states its own branch naming rule (in its `CLAUDE.md` or contributing guide), compare the name with that rule; when it states none, compare it with `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches" (plugin installs: `refs/HOW-WE-WORK.md` of the sc-recommend skill). On a mismatch print one line that says which rule the name breaks, then continue with the create: do not refuse, rename or ask because of the name. A branch that the host project's `.github/branch-roles.conf` names for a role (development, staging, release) gets no note; with no roles file, no name is skipped.
+4. Run `git switch -c '<name>'`. The new branch starts at the current HEAD; say which sha that is.
+5. Read back with `git branch --show-current` (it must print the name) and `git rev-parse HEAD` (it must equal the sha before the call).
+6. Report as `SKILL.md` says: the checks, the argv as run, the result, HEAD before and after (the same sha), the index and work tree unchanged. Undo advice, printed and never run: `git switch '<previous branch>'` returns to where you were; the new branch stays.
 
 ## switch
 
diff --git a/src/superclaude/commands/git.md b/src/superclaude/commands/git.md
index 98995c6f2..36115ba32 100644
--- a/src/superclaude/commands/git.md
+++ b/src/superclaude/commands/git.md
@@ -80,8 +80,8 @@ The full behavioral specification is in `~/.claude/skills/sc-git-protocol/SKILL.
 /sc:git add src/app.py tests/test_app.py
 /sc:git commit src/app.py --message "fix: handle empty input"
 /sc:git commit --smart-commit
-/sc:git branch create feature/login
-/sc:git branch switch feature/login
+/sc:git branch create clayphi/issue-289-wtrule
+/sc:git branch switch clayphi/issue-289-wtrule
 /sc:git submodule status
 /sc:git submodule update libs/core --url libs/core=https://example.com/libs/core.git
 /sc:git submodule commit-pointer libs/core --smart-commit
diff --git a/src/superclaude/skills/sc-git-protocol/refs/branch.md b/src/superclaude/skills/sc-git-protocol/refs/branch.md
index 42d57a03c..e2f172e17 100644
--- a/src/superclaude/skills/sc-git-protocol/refs/branch.md
+++ b/src/superclaude/skills/sc-git-protocol/refs/branch.md
@@ -14,9 +14,10 @@ No snapshot pin is taken: `create` leaves the work tree as it is, and `switch` o
 
 1. Refuse `protected-branch` when the name equals a name in `PROTECTED_BRANCHES` (the list in `safety.md`), or the default branch that `git symbolic-ref --short refs/remotes/origin/HEAD` names once its leading `origin/` is removed. When that ref is not set, the fixed names still apply.
 2. Refuse in words, "the branch name already exists", when `git show-ref --verify --quiet 'refs/heads/<name>'` exits 0. The existing branch is not touched.
-3. Run `git switch -c '<name>'`. The new branch starts at the current HEAD; say which sha that is.
-4. Read back with `git branch --show-current` (it must print the name) and `git rev-parse HEAD` (it must equal the sha before the call).
-5. Report as `SKILL.md` says: the checks, the argv as run, the result, HEAD before and after (the same sha), the index and work tree unchanged. Undo advice, printed and never run: `git switch '<previous branch>'` returns to where you were; the new branch stays.
+3. **Naming note: a warning, never a refusal.** When the host project states its own branch naming rule (in its `CLAUDE.md` or contributing guide), compare the name with that rule; when it states none, compare it with `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches" (plugin installs: `refs/HOW-WE-WORK.md` of the sc-recommend skill). On a mismatch print one line that says which rule the name breaks, then continue with the create: do not refuse, rename or ask because of the name. A branch that the host project's `.github/branch-roles.conf` names for a role (development, staging, release) gets no note; with no roles file, no name is skipped.
+4. Run `git switch -c '<name>'`. The new branch starts at the current HEAD; say which sha that is.
+5. Read back with `git branch --show-current` (it must print the name) and `git rev-parse HEAD` (it must equal the sha before the call).
+6. Report as `SKILL.md` says: the checks, the argv as run, the result, HEAD before and after (the same sha), the index and work tree unchanged. Undo advice, printed and never run: `git switch '<previous branch>'` returns to where you were; the new branch stays.
 
 ## switch
 
diff --git a/tests/skills/test_git_protocol.py b/tests/skills/test_git_protocol.py
index 166ccd62e..3c5771e43 100644
--- a/tests/skills/test_git_protocol.py
+++ b/tests/skills/test_git_protocol.py
@@ -309,6 +309,25 @@ def test_the_skill_files_name_the_bulky_evidence_refusal(path):
     assert "`bulky-evidence`" in _text(path)
 
 
+# --- the naming note of branch create (issue 1418) -----------------------------------------
+
+
+def test_branch_create_warns_on_a_naming_mismatch_and_never_refuses():
+    text = _text(REFS_DIR / "branch.md")
+    create = text.split("\n## create\n", 1)[1].split("\n## switch\n", 1)[0]
+    note = next(ln for ln in create.splitlines() if "Naming note" in ln)
+    assert "never a refusal" in note
+    assert "~/.claude/HOW-WE-WORK.md" in note and "Worktrees and branches" in note
+    assert "then continue with the create" in note
+    # after the existing-name refusal, before the create itself
+    assert create.index("the branch name already exists") < create.index(note)
+    assert create.index(note) < create.index("Run `git switch -c '<name>'`")
+    # the refusals and the name check keep their wording
+    assert "Refuse `protected-branch` when the name equals a name in" in create
+    assert 'Refuse in words, "the branch name already exists"' in create
+    assert "must pass `git check-ref-format --branch '<name>'` (exit 0)" in text
+
+
 # --- plugin mirror (FR-014) ------------------------------------------------------------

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
