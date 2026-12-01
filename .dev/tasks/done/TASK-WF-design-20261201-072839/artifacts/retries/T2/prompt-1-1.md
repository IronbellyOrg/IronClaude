0d7b7514859bb6c1a5fd08cc966cf66559d6e542
Review one task for spec compliance.

Task brief: ## Task 2: Add the Secrets line to the common block and the contract template

Depends on: Task 1

In `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, add one line to the `common` block after the paragraph that begins "Only the coordinator writes to an issue" (line 22) and before the paragraph that begins "At the start of every stage" (line 24): the `Secrets:` text of spec section 5.1 (the fenced block under "Final text"). In `src/superclaude/core/WORKER-CONTRACT.md`, add the identical line to the section 5 template block (lines 341-350), directly after the `Outward actions:` line (line 348) and before the `Command:` line. The line must hold none of `git commit`, `git push`, `/sc:pr-submit`, `--monitor`, no code span and no angle bracket.

Acceptance criteria (ids as written here):
T2.AC1: T6 passes: for levels `worktree` and `full`, with and without `--submit`, and for no stage and each stage in `STAGES`, the rendered prompt has exactly one line starting `Secrets:` and it equals the contract's line.
T2.AC2: `tests/issue_pipeline/test_brief.py` passes unedited (its five-prefix comparison at lines 252-276 is not affected by a sixth line).
T2.AC3: `test_st8_common_block_carries_the_required_statements` and `test_st8_pr_tokens_live_only_in_the_submit_block_and_the_worktree_prohibition` in `tests/skills/test_issue_protocol.py` pass unedited.
T2.AC4: The tests in `tests/skills/test_worker_contract.py` that read the section 5 template (the phrase check near line 484 and the template-lines checks at lines 870-914) pass unedited.
Global constraints: - Plan A of the source is the design to build: the owner answered R7 (accept the scope cut) yes and R2 (ship the round renderer) yes in chat on 2026-12-01 (source section 8). The other rulings keep the spec's defaults.
- Every sentence of prompt text is normative in `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec"): section 5.1 (Secrets), 5.2 (the six `submit` steps), 5.2a (the Fixes or Refs sentence), 5.3 (the skill sentence) and section 6 (the `round` block). Copy the fenced text byte for byte. Add no wording of your own. Use plain punctuation: no em dashes and no en-dash ranges.
- Edit only files under `src/superclaude/` and `tests/`, apart from the files a task writes to its own `./artifacts/` folder. The `.claude/` copies are produced by `make sync-dev` and are never edited by hand.
- Do not change `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py` or `tests/issue_pipeline/test_brief.py` (source section 4.4 and test T18).
- No issue text may reach a prompt. The only slots are `<N>` and `<R>` everywhere, plus `<ROUND>` and `<PRS>` inside the `round` block only. The literal `<K>` in the `worktree` block of `launch-prompt.md` (line 27) is left untouched.
- Step 1 of the `submit` block (the `gh pr list --repo <R> --head <branch> --state all` step, line 39 today) stays byte-identical, so `test_pr425`, `test_st12` and its classification key keep their text.
- The `launch` subcommand of `orca_worktree.py` and the keep logic of `cmd_prompt` (lines 893-905) are not changed.
- Run Python and tests with `uv run`. This run makes no commit, no push and no pull request; the owner opens the pull request.
- Run the tasks in numeric order. A `Depends on:` line names only the minimum a task needs, not the order.
- Every line number in this plan is a line of the file as it is committed before Task 1. Once an earlier task has edited the same file, find the text, not the number: Task 2 moves the lines of `launch-prompt.md` below line 22 down by two, Task 7 moves the lines of `tests/skills/test_issue_protocol.py` below line 309 down by one, and Task 8 moves the lines of `orca_worktree.py` below line 853.
- If an acceptance check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/`; never weaken a test to make a check pass.
Start sha: 0d7b7514859bb6c1a5fd08cc966cf66559d6e542
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
index b9c52d041..b1e5b2da8 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md
@@ -21,6 +21,8 @@ Never merge anything, and never push to `master` or `main`.
 
 Only the coordinator writes to an issue, a label or a Project. You never post an issue comment, never change an issue, a label or a Project field, and never run the coordinator's completion step; you report only through your result file (the last step below).
 
+Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
+
 At the start of every stage, including a stage a person tells you in this session to begin, first delete `.dev/issues/<N>/result.md` if it exists, then write `.dev/issues/<N>/stage.md` with exactly one line `stage: <research|spec|plan|implement|debug>` (the word of the stage you are starting). The coordinator reads `stage.md` to move the Project Status; you never move it yourself.
 
 <!-- block:worktree -->

diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 5ec29ded5..b82646232 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -346,6 +346,7 @@ Local commit: not authorized
 Report directory: <directory unique to this Task>
 Worktree: <shared feature worktree | child worktree created by Orca with worker-start --worktree new-child --base-branch <feature branch> --setup <skip | run (only when named in the user's instruction)> | path:<existing worktree>>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
+Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
 Command: /sc:<name> <arguments> --unattended <report-directory-flag> <other flags this command's brief rule requires>
 ```
 

Codegraph context
index_state: fresh
checked_at: 2026-12-01T07:57:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: dependents of the changed text that are not in the touched set (Grep and Read, none of them edited): tests/skills/test_issue_protocol.py (test_st8_common_block_carries_the_required_statements, test_st8_pr_tokens_live_only_in_the_submit_block_and_the_worktree_prohibition, test_r23_*), tests/skills/test_issue_orca_worktree.py (test_pr1 to test_pr4, test_pr425_*), tests/skills/test_worker_contract.py (the section 5 template checks), tests/issue_pipeline/test_brief.py (five-prefix comparison, lines 252-276), tests/skills/test_launch_prompt_handoff.py (T6).
Task-owned evidence (read it yourself; a task artifact, not a retry file): ./artifacts/t2-checks.log under .dev/tasks/to-do/TASK-WF-design-20261201-072839/ holds the T6 run, the pytest summary line of each existing file named above, and the state of the new test file.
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
