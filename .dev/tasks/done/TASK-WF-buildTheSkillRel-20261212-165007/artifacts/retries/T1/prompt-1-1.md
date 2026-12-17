cbf3a6825f4356e1de97b5dee6d5ab7e43f0a497
Review one task for spec compliance.

Task brief: Task 1 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (the section "## Task 1: Create the build branch from origin/integration and restore the design folders", plan lines 33-41; read them). Work asked: run `git fetch origin`; create the branch `clayphi/issue-1269` from `origin/integration` in this worktree; restore `.dev/designs/20261210-release` and `.dev/brainstorms/20261210-release` from branch `clayphi/release-skill` with `git checkout clayphi/release-skill -- <both paths>`; unstage them at once with `git restore --staged <both paths>` (they stay as untracked working-tree files); leave `.dev/issues/1269/` untracked and unstaged; stage the package with `git add .dev/tasks`; commit and push nothing.
AC ids in bullet order:
T1.AC1: `git branch --show-current` prints `clayphi/issue-1269` and `git merge-base --is-ancestor origin/integration HEAD` exits 0.
T1.AC2: `.github/branch-roles.conf` exists and `src/superclaude/commands/pr-submit.md` contains `--frozen-head`.
T1.AC3: `.dev/designs/20261210-release/design.md` and `.dev/brainstorms/20261210-release/merged-requirements.md` exist in the working tree, `.dev/issues/1269/` is untracked and unstaged, and this package folder under `.dev/tasks/` shows as staged in `git status --short`.
T1.AC4: Nothing is committed or pushed and nothing under `.claude/` is staged; `git diff --cached --name-only` lists no path under `.dev/designs/` or `.dev/brainstorms/`.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: cbf3a6825f4356e1de97b5dee6d5ab7e43f0a497
Diff against the start snapshot: This task changes git state (a branch switch), so the textual diff against the start snapshot is the whole base difference between the two branches and is not the review package. The review package is the touched set `.dev/designs/20261210-release`, `.dev/brainstorms/20261210-release` and `.dev/tasks/` plus the live git state. You may run read-only commands (git, ls, grep, cat, test; no edits, no git writes). Start snapshot tree: cbf3a6825f4356e1de97b5dee6d5ab7e43f0a497 (old branch clayphi/release-skill plus untracked files). Checks to run yourself: `git branch --show-current`; `git merge-base --is-ancestor origin/integration HEAD; echo $?`; `ls .github/branch-roles.conf`; `grep -c -e '--frozen-head' src/superclaude/commands/pr-submit.md`; `git status --short`; `git diff --cached --name-only`; `git log origin/integration..HEAD --oneline`; `git ls-remote --heads origin clayphi/issue-1269`; `git diff cbf3a6825f4356e1de97b5dee6d5ab7e43f0a497 --stat -- .dev/designs/20261210-release .dev/brainstorms/20261210-release` (the restore is byte-identical to the start snapshot, so an empty result is expected). Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/release-skill projectPath=/home/coder/workspaces/worktrees/IronClaude/release-skill; call codegraph only when index_state: fresh, never to widen scope.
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
