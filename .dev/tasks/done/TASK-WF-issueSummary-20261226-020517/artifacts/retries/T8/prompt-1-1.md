867035a75f4bce0115eeb798f6c25036ae55b359
Review one task for spec compliance.

Task brief: 
## Task 8: Name the release exceptions in the release guide and the three release skills

Depends on: Task 2

Covers: REQ-1418005

Edit these five files and two test files; change no command line, branch name or step order in any of them.

- `docs/developer-guide/release-procedure.md`, at the `post-release-vX.Y.Z` step (line 255): one sentence saying that `post-release-vX.Y.Z` is an exception to the work-branch form, listed under "Also allowed as named" in `HOW-WE-WORK.md`, section "Worktrees and branches" (link `../../src/superclaude/core/HOW-WE-WORK.md`). The pinned line `git switch -c post-release-vX.Y.Z origin/<development>` stays as it is.
- `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`, at the Wave 3 line that reads the current branch (line 67) or in its "Will not" list near line 114: one sentence saying that the prep branch it finds (for example `release-prep-<date>-<time>`, made by the release pipeline) is an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", and that this skill takes the branch as it is and never renames or creates one.
- `src/superclaude/skills/sc-post-release-protocol/SKILL.md`, the "Branch discipline" guardrail (line 454): one sentence saying that the feature branch is named by the host project's own rule first and, where it states none, by `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", where `post-release-vX.Y.Z` is listed under "Also allowed as named" as an exception to the work-branch form.
- `src/superclaude/skills/sc-release-testing-protocol/refs/promote.md`, near the bookmark deletion step (line 58) but outside the numbered command list: one sentence saying that the bookmark `promote-<sha7>` is a temporary name and an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches".
- `src/superclaude/skills/sc-release-testing-protocol/refs/fix.md`, after the fix agent bullet (line 7): one sentence saying that the fix worktree name `issue-<n>-<words>` is the ordinary form of `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", not an exception.
- `tests/skills/test_release_prep_protocol.py`: one assertion that the prep skill holds the pointer and still says it makes no worktree or checkout.
- `tests/skills/test_release_testing_protocol.py`: one assertion that `refs/promote.md` and `refs/fix.md` each hold the pointer, that `promote.md` still holds `git push origin --delete promote-<sha7>` and that `fix.md` still holds `--name issue-<n>-<words>`.

Acceptance criteria:
- Each of the five files names its own case (exception or ordinary form) and holds `HOW-WE-WORK.md` and `Worktrees and branches`; the three skill files use the installed path and hold no new `src/superclaude` path.
- The promotion bookmark name, the post-release branch name, the release-prep steps and the issue-based fix worktree form are unchanged: `git diff` of the five files shows added sentences only.
- `uv run pytest tests/skills/test_release_prep_protocol.py tests/skills/test_release_testing_protocol.py tests/docs/test_release_procedure.py tests/skills/test_worker_contract.py -q` passes, including the new assertions.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-release-prep-protocol/SKILL.md:67

AC ids: the bullets under "Acceptance criteria:" are T8.AC1, T8.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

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

Start sha: 867035a75f4bce0115eeb798f6c25036ae55b359
Diff against the start snapshot: 
diff --git a/docs/developer-guide/release-procedure.md b/docs/developer-guide/release-procedure.md
index 09b992dad..20fd3d911 100644
--- a/docs/developer-guide/release-procedure.md
+++ b/docs/developer-guide/release-procedure.md
@@ -255,6 +255,8 @@ git fetch origin
 git switch -c post-release-vX.Y.Z origin/<development>
 ```
 
+`post-release-vX.Y.Z` is an exception to the work-branch form, listed under "Also allowed as named" in [`HOW-WE-WORK.md`](../../src/superclaude/core/HOW-WE-WORK.md), section "Worktrees and branches".
+
 A branch cut before the release-prep PR merged carries the old version metadata, and the WARN bullet of Wave 0 of `sc-post-release-protocol` then raises a false release-integrity finding. Then run in Claude Code:
 
 ```text
diff --git a/src/superclaude/skills/sc-post-release-protocol/SKILL.md b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
index 911bfc8c7..602d3601b 100644
--- a/src/superclaude/skills/sc-post-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-post-release-protocol/SKILL.md
@@ -451,7 +451,7 @@ On completion, report these fields (and emit the RESULT header above) for a call
 
 ## Guardrails
 
-- **Branch discipline** — work on a feature branch off the default branch resolved in Wave 1; never commit directly to that branch. Commit/push only when the user asks.
+- **Branch discipline** — work on a feature branch off the default branch resolved in Wave 1; never commit directly to that branch. Commit/push only when the user asks. Name the feature branch by the host project's own rule first; where it states none, by `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", where `post-release-vX.Y.Z` is listed under "Also allowed as named" as an exception to the work-branch form.
 - **Anchor route working tree** (the anchor route only): on the anchor route the edits stay in the caller's working tree on the caller's branch; this protocol makes no branch, no worktree and no commit of its own.
 - **PR target** — open PRs against the repo's own `origin`, with `--base <default-branch>` (the Wave 1 value; a value that came from the offline fallback is never used as a PR base: ask the user) and its contribution conventions. Also name the target repository explicitly on every pull request command, set from the `origin` remote, because in a fork the default can be the parent; if the host repo names a PR command, use it. **Never retarget a PR at anything other than `origin`** (a fork's upstream, or any other repo) without explicit user authorization in the same session. A wrong PR target is a high-cost mistake — especially when a plausible sibling repo exists in the same org, which is exactly when a hardcoded owner/name would misfire. Resolve the target from `git remote -v` at runtime, never from memory.
 - **Never stage machine-generated / sync-output dirs** — respect whatever the host repo marks as generated or vendored (check its `.gitignore` and docs) and don't `git add` those paths. Note the convention varies: some repos gitignore such dirs, others commit them — follow the host repo's actual practice, don't assume.
diff --git a/src/superclaude/skills/sc-release-prep-protocol/SKILL.md b/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
index 58330bdb3..adbae1e99 100644
--- a/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-prep-protocol/SKILL.md
@@ -112,6 +112,7 @@ Every sentence about the pull request takes its words from this skill, the scrip
 - Run a step of the page after the prep stop, or any release testing or release command, or print a command for a person to run (for the docs or for anything after the merge).
 - Run again after the merge, or run `check --pr`: that check belongs to release testing.
 - Choose a version of its own (it reports the version the script picked by the rule, and the owner may type another above the newest release tag), or make a worktree or a checkout.
+- Rename or create a branch: the prep branch it finds (for example `release-prep-<date>-<time>`, made by the release pipeline) is an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", and this skill takes it as it is.
 - Post to GitHub except through pr-submit, or ask the owner a question.
 - Edit a file outside the five paths, except through `DOCS_SYNC`, which commits apart and leaves the five untouched.
 - Write a status or escalation sentence of its own beyond the three sentences above the result line.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/fix.md b/src/superclaude/skills/sc-release-testing-protocol/refs/fix.md
index 85b54f102..0263f9909 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/fix.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/fix.md
@@ -5,6 +5,7 @@ Loaded in wave 3 of `SKILL.md`; `<staging>` is the staging role value of the `PR
 ## Who authors a fix
 
 - One fix agent per bug issue, made by this session: `orca worktree create --name issue-<n>-<words> --base-branch origin/<staging> --agent claude --prompt "<the fix brief>"`. `<n>` is the bug issue. The base is the staging branch of `origin`, so the fix is cut from the code under test.
+- The worktree name `issue-<n>-<words>` is the ordinary form of `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches", not an exception.
 - The worktree is always made together with its agent: never leave out `--agent claude --prompt`. Never pass an Orca link flag (`--issue`, `--pr`): the project rules forbid them.
 - `/sc:issue --claim` is not this route: it cuts from the default branch, not the staging branch. `/sc:pr-submit` is not an author either: it edits only to fix review findings.
 - This session never edits product source in the owner's checkout.
diff --git a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
index 15e763b33..e574b3a61 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
@@ -59,6 +59,8 @@ Only when the owner says so in chat; there is no flag. If fixes were merged into
 3. Close the open sub-issues: list them with `gh api repos/<R>/issues/<P>/sub_issues --paginate --jq '.[] | select(.state == "open") | .number'`, then `gh issue close <n> --repo <R> --reason "not planned"` for each.
 4. Close the parent: `gh issue close <P> --repo <R> --reason "not planned"`.
 
+The bookmark `promote-<sha7>` is a temporary name and an exception to the work-branch form, listed under "Also allowed as named" in `~/.claude/HOW-WE-WORK.md`, section "Worktrees and branches".
+
 The next `check` decides what can run. After `tree_differs` the promotion pull request is already merged and these commands do not undo it: stop and tell the owner; the way out is a revert pull request into staging, which a person decides. After a release merge that was decided not to be tagged, command 1 is a no-op and the flow-back is the merge-back `release` already made.
 
 ## Flow-back
diff --git a/tests/skills/test_release_prep_protocol.py b/tests/skills/test_release_prep_protocol.py
index 11abf4f8a..89315203f 100644
--- a/tests/skills/test_release_prep_protocol.py
+++ b/tests/skills/test_release_prep_protocol.py
@@ -54,7 +54,8 @@ def test_required_sections_exist():
 
 
 def test_the_stop_codes_of_the_error_table_equal_those_in_the_text():
-    code = re.compile(r"E-[A-Z]+(?:-[A-Z]+)*")
+    # \b: the file name HOW-WE-WORK.md holds "E-WORK" and is not a stop code
+    code = re.compile(r"\bE-[A-Z]+(?:-[A-Z]+)*")
     in_table = set(code.findall(section("Error handling")))
     elsewhere = set(code.findall(TEXT.replace(section("Error handling"), "")))
     assert in_table == {
@@ -116,6 +117,15 @@ def test_the_skill_never_pushes_merges_or_posts_by_itself():
     assert not re.search(r"\bgit\s+(push|merge|tag)\b|\bgh\s+(pr|api)\b", TEXT)
 
 
+def test_the_prep_branch_name_points_to_the_naming_rule():
+    # Issue 1418: the prep branch is an allowed name of the guide; prep never makes one.
+    will_not = section("Will Not Do")
+    assert "~/.claude/HOW-WE-WORK.md" in will_not
+    assert "Worktrees and branches" in will_not
+    assert "Also allowed as named" in will_not
+    assert "or make a worktree or a checkout" in will_not
+
+
 @pytest.mark.parametrize(
     "word",
     [
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index 5845dfc41..17087ad84 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -837,6 +837,16 @@ def test_every_refusal_token_of_the_scripts_is_named_in_the_text() -> None:
         assert own, name
 
 
+def test_promote_and_fix_refs_point_to_the_naming_rule() -> None:
+    # Issue 1418: the bookmark is an allowed name of the guide; the fix name is ordinary.
+    promote = PROMOTE_MD.read_text(encoding="utf-8")
+    fix = FIX_MD.read_text(encoding="utf-8")
+    for text in (promote, fix):
+        assert "~/.claude/HOW-WE-WORK.md" in text and "Worktrees and branches" in text
+    assert "git push origin --delete promote-<sha7>" in promote
+    assert "--name issue-<n>-<words>" in fix
+
+
 def test_the_six_refusals_of_check_are_in_promote_md_in_the_header_order() -> None:
     found = re.search(
         r"Tokens\s*:\s*(.*?)\s*\(the six lines of check, in that order\)",

Codegraph context
index_state: fresh
checked_at: 2026-12-26T02:13:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changed no symbol definition that code outside its own diff depends on (Markdown is not in the index; new test functions have no callers).

Implementer note for the reviewer (context, judge it yourself): tests/skills/test_release_prep_protocol.py also changes one existing line. The stop-code pattern of test_the_stop_codes_of_the_error_table_equal_those_in_the_text gained a leading \b, because the file name HOW-WE-WORK.md, which this task must add to the skill text, contains the letters "E-WORK" and the old pattern counted them as a stop code. In sc-post-release-protocol/SKILL.md the sentence is appended to an existing bullet, so that one line shows as changed.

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
