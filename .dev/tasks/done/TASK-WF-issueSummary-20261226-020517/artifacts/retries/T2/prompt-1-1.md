7703823fa27ae48451e7f510db0f9096e531e1d4
Review one task for spec compliance.

Task brief: 
## Task 2: Put the other allowed names into the guide section and refresh its plugin copy

Depends on: Task 1

Covers: REQ-1418001, REQ-1418008

Edit `src/superclaude/core/HOW-WE-WORK.md`, section "Worktrees and branches" (lines 410-418) only, then copy the whole file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.

Make exactly these six edits. The resulting section, measured at 498 words with the test's own count and with every old and new key phrase exactly once, is in `.dev/tasks/archive/TASK-WF-issueSummary-20261226-012023/artifacts/guide-section-draft.md` (review finding N1); use it as the text to reach.

- Line 412: remove the sentence "A worktree is a second checkout on its own branch." (a definition, not a rule).
- Line 415: remove the last sentence "A removed worktree means a new one." ("while it still exists" and the first bullet already say it). The sentence before it stays whole, with all five named states: "Any other state (PR closed unmerged, no PR, several worktrees, a worktree missing from `orca worktree list`, anything unknown): stop and ask."
- Line 416: end the last sentence at "it must still match on repository, issue and branch." (remove ", because that match proves it is the same work", a reason, not a rule).
- Line 417: remove " (cleanup reads it as an issue)" after "no run of 2 to 4 digits" (a reason, not a rule).
- Line 417: change "A login that has a run of" to "A login with a run of".
- Line 417: after "keeps the launcher's `issue-<N>` name." and before "After creation", add: "Work with no issue: `<login>/<words>`, same limits. Also allowed as named: `release-prep-<date>-<time>`, `post-release-vX.Y.Z`, `promote-<sha7>`, `auto/upstream/...`, a child worktree's generated name. Another project's own rule comes first. A mismatch is warned, never refused."

If the count is over 500 after these edits, stop and report; do not drop a rule, a named state or a pinned phrase, and do not raise the cap.

Acceptance criteria:
- The section states the form for work with no issue, the five other allowed names, the host-project precedence and the warning-only rule, and still states every rule it stated before, including "several worktrees" and "a worktree missing from `orca worktree list`" as reasons to stop and ask; `len(section.split())` is at most 500; the section is pure ASCII and does not hold the word "exception".
- `uv run pytest tests/core/test_how_we_work_worktree_policy.py tests/core/test_claude_md_worktree_rule.py tests/commands/test_routing_plugin_parity.py -q` passes except for `agreement_errors` findings about files that Tasks 3 to 9 change; every `_KEY_PHRASES` case, the word cap, the backticked example check and `test_mirror_is_byte_identical` pass.
- `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` reports no difference, and no line of the guide outside the section changed.
- Start state: none, reads no runtime id at start: src/superclaude/core/HOW-WE-WORK.md:417

AC ids: the bullets under "Acceptance criteria:" are T2.AC1, T2.AC2, ... in order. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1418. Package root (./artifacts/ resolves here): /home/coder/workspaces/worktrees/IronClaude/issue-1418/.dev/tasks/to-do/TASK-WF-issueSummary-20261226-020517.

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

Start sha: 7703823fa27ae48451e7f510db0f9096e531e1d4
Diff against the start snapshot: 
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 960dfa099..0b71801ef 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -409,12 +409,12 @@ The `changes_files` column is not a zero-write promise: `yes` includes requested
 
 ## Worktrees and branches
 
-A worktree is a second checkout on its own branch. Orca creates every worktree, with an agent, at its default location (never raw `git worktree add`). The creator owns the agent; no session creates a worktree for itself.
+Orca creates every worktree, with an agent, at its default location (never raw `git worktree add`). The creator owns the agent; no session creates a worktree for itself.
 
 - **New work gets a new worktree and branch.** One writer per worktree; a second writer gets its own. Supervised workers follow `~/.claude/WORKER-CONTRACT.md`.
-- **A fix to delivered work reuses the original worktree while it still exists, after these checks:** same repository, issue and branch; the issue is open (a closed one needs a bug issue `#<M>` named in the fix PR); no other live agent (`orca terminal list`); no uncommitted changes; the PR that counts (`gh pr list --repo <owner>/<repo> --head <branch> --state all`: newest merged, else newest) is merged and none is open. `git fetch origin`, `git merge --ff-only origin/<base>`, check that HEAD moved, and run `orca agent launch`. Any other state (PR closed unmerged, no PR, several worktrees, a worktree missing from `orca worktree list`, anything unknown): stop and ask. A removed worktree means a new one.
-- **Check before `/sc:issue --claim` or a Project Status change.** A claim reuses the worktree it finds and starts its agent at once; the watcher claims by itself. Neither refuses an issue that already has a worktree; the iteration start check asks the owner first. A re-run of the claim's own earlier run (no `launch` entry in its `worktree.json`) is exempt. A handoff of unfinished work after the first session has stopped skips only the already-claimed check: it must still match on repository, issue and branch, because that match proves it is the same work.
-- **Names:** `<login>/issue-<N>[-<words>]`, at most 24 characters, no spaces; `<login>` is `gh api user --jq .login`. Create with `--name issue-<N>-<words>`; Orca adds the login (use `--branch` if it does not). Words are lowercase letters and digits with no run of 2 to 4 digits (cleanup reads it as an issue). Example: `clayphi/issue-289-wtrule` (24). When the words do not fit, drop them and keep `<login>/issue-<N>`; never stop on it, even when that is over 24. A login that has a run of 2 to 4 digits is left out: use `issue-<N>-<words>`. A worktree made by the claim launcher keeps the launcher's `issue-<N>` name. After creation the agent checks `git branch --show-current` and may run `git branch -m` before any push; never switch branches in a worktree.
+- **A fix to delivered work reuses the original worktree while it still exists, after these checks:** same repository, issue and branch; the issue is open (a closed one needs a bug issue `#<M>` named in the fix PR); no other live agent (`orca terminal list`); no uncommitted changes; the PR that counts (`gh pr list --repo <owner>/<repo> --head <branch> --state all`: newest merged, else newest) is merged and none is open. `git fetch origin`, `git merge --ff-only origin/<base>`, check that HEAD moved, and run `orca agent launch`. Any other state (PR closed unmerged, no PR, several worktrees, a worktree missing from `orca worktree list`, anything unknown): stop and ask.
+- **Check before `/sc:issue --claim` or a Project Status change.** A claim reuses the worktree it finds and starts its agent at once; the watcher claims by itself. Neither refuses an issue that already has a worktree; the iteration start check asks the owner first. A re-run of the claim's own earlier run (no `launch` entry in its `worktree.json`) is exempt. A handoff of unfinished work after the first session has stopped skips only the already-claimed check: it must still match on repository, issue and branch.
+- **Names:** `<login>/issue-<N>[-<words>]`, at most 24 characters, no spaces; `<login>` is `gh api user --jq .login`. Create with `--name issue-<N>-<words>`; Orca adds the login (use `--branch` if it does not). Words are lowercase letters and digits with no run of 2 to 4 digits. Example: `clayphi/issue-289-wtrule` (24). When the words do not fit, drop them and keep `<login>/issue-<N>`; never stop on it, even when that is over 24. A login with a run of 2 to 4 digits is left out: use `issue-<N>-<words>`. A worktree made by the claim launcher keeps the launcher's `issue-<N>` name. Work with no issue: `<login>/<words>`, same limits. Also allowed as named: `release-prep-<date>-<time>`, `post-release-vX.Y.Z`, `promote-<sha7>`, `auto/upstream/...`, a child worktree's generated name. Another project's own rule comes first. A mismatch is warned, never refused. After creation the agent checks `git branch --show-current` and may run `git branch -m` before any push; never switch branches in a worktree.
 - **Lessons before removal.** The owner pins the worktree when the PR opens. After the merge the owner posts a Lessons comment on the issue (what happened, evidence by PR or commit, action) or "no reusable lesson", runs `/sc:closeout`, then unpins. A worktree with no issue keeps its lessons in its own `.dev/` notes; `/sc:worktrees` saves them to the evidence repo before removal (issue 881 covers a worktree with no merged pull request). A person runs `/sc:worktrees archive`, `retire` and `--apply` (the coordinator may, after the person's yes), and checks that comment first, because cleanup reads none.
 
 ## Orca coordination
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 960dfa099..0b71801ef 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -409,12 +409,12 @@ The `changes_files` column is not a zero-write promise: `yes` includes requested
 
 ## Worktrees and branches
 
-A worktree is a second checkout on its own branch. Orca creates every worktree, with an agent, at its default location (never raw `git worktree add`). The creator owns the agent; no session creates a worktree for itself.
+Orca creates every worktree, with an agent, at its default location (never raw `git worktree add`). The creator owns the agent; no session creates a worktree for itself.
 
 - **New work gets a new worktree and branch.** One writer per worktree; a second writer gets its own. Supervised workers follow `~/.claude/WORKER-CONTRACT.md`.
-- **A fix to delivered work reuses the original worktree while it still exists, after these checks:** same repository, issue and branch; the issue is open (a closed one needs a bug issue `#<M>` named in the fix PR); no other live agent (`orca terminal list`); no uncommitted changes; the PR that counts (`gh pr list --repo <owner>/<repo> --head <branch> --state all`: newest merged, else newest) is merged and none is open. `git fetch origin`, `git merge --ff-only origin/<base>`, check that HEAD moved, and run `orca agent launch`. Any other state (PR closed unmerged, no PR, several worktrees, a worktree missing from `orca worktree list`, anything unknown): stop and ask. A removed worktree means a new one.
-- **Check before `/sc:issue --claim` or a Project Status change.** A claim reuses the worktree it finds and starts its agent at once; the watcher claims by itself. Neither refuses an issue that already has a worktree; the iteration start check asks the owner first. A re-run of the claim's own earlier run (no `launch` entry in its `worktree.json`) is exempt. A handoff of unfinished work after the first session has stopped skips only the already-claimed check: it must still match on repository, issue and branch, because that match proves it is the same work.
-- **Names:** `<login>/issue-<N>[-<words>]`, at most 24 characters, no spaces; `<login>` is `gh api user --jq .login`. Create with `--name issue-<N>-<words>`; Orca adds the login (use `--branch` if it does not). Words are lowercase letters and digits with no run of 2 to 4 digits (cleanup reads it as an issue). Example: `clayphi/issue-289-wtrule` (24). When the words do not fit, drop them and keep `<login>/issue-<N>`; never stop on it, even when that is over 24. A login that has a run of 2 to 4 digits is left out: use `issue-<N>-<words>`. A worktree made by the claim launcher keeps the launcher's `issue-<N>` name. After creation the agent checks `git branch --show-current` and may run `git branch -m` before any push; never switch branches in a worktree.
+- **A fix to delivered work reuses the original worktree while it still exists, after these checks:** same repository, issue and branch; the issue is open (a closed one needs a bug issue `#<M>` named in the fix PR); no other live agent (`orca terminal list`); no uncommitted changes; the PR that counts (`gh pr list --repo <owner>/<repo> --head <branch> --state all`: newest merged, else newest) is merged and none is open. `git fetch origin`, `git merge --ff-only origin/<base>`, check that HEAD moved, and run `orca agent launch`. Any other state (PR closed unmerged, no PR, several worktrees, a worktree missing from `orca worktree list`, anything unknown): stop and ask.
+- **Check before `/sc:issue --claim` or a Project Status change.** A claim reuses the worktree it finds and starts its agent at once; the watcher claims by itself. Neither refuses an issue that already has a worktree; the iteration start check asks the owner first. A re-run of the claim's own earlier run (no `launch` entry in its `worktree.json`) is exempt. A handoff of unfinished work after the first session has stopped skips only the already-claimed check: it must still match on repository, issue and branch.
+- **Names:** `<login>/issue-<N>[-<words>]`, at most 24 characters, no spaces; `<login>` is `gh api user --jq .login`. Create with `--name issue-<N>-<words>`; Orca adds the login (use `--branch` if it does not). Words are lowercase letters and digits with no run of 2 to 4 digits. Example: `clayphi/issue-289-wtrule` (24). When the words do not fit, drop them and keep `<login>/issue-<N>`; never stop on it, even when that is over 24. A login with a run of 2 to 4 digits is left out: use `issue-<N>-<words>`. A worktree made by the claim launcher keeps the launcher's `issue-<N>` name. Work with no issue: `<login>/<words>`, same limits. Also allowed as named: `release-prep-<date>-<time>`, `post-release-vX.Y.Z`, `promote-<sha7>`, `auto/upstream/...`, a child worktree's generated name. Another project's own rule comes first. A mismatch is warned, never refused. After creation the agent checks `git branch --show-current` and may run `git branch -m` before any push; never switch branches in a worktree.
 - **Lessons before removal.** The owner pins the worktree when the PR opens. After the merge the owner posts a Lessons comment on the issue (what happened, evidence by PR or commit, action) or "no reusable lesson", runs `/sc:closeout`, then unpins. A worktree with no issue keeps its lessons in its own `.dev/` notes; `/sc:worktrees` saves them to the evidence repo before removal (issue 881 covers a worktree with no merged pull request). A person runs `/sc:worktrees archive`, `retire` and `--apply` (the coordinator may, after the person's yes), and checks that comment first, because cleanup reads none.
 
 ## Orca coordination

Implementer check output (verify it yourself): `uv run pytest tests/core/test_how_we_work_worktree_policy.py tests/core/test_claude_md_worktree_rule.py tests/commands/test_routing_plugin_parity.py -q` printed `1 failed, 146 passed`; the one failure is `test_instruction_files_agree_with_the_guide` with 34 agreement errors.

Codegraph context
index_state: fresh
checked_at: 2026-12-26T02:13:27Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1418
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1418
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changed Markdown only, which the index does not hold, and no symbol definition changed.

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
