f3b547a1f1833f8f520e703796f91a2c63ad8ad5
Review one task for spec compliance.

Task brief: ## Task 3: Give each of the 13 shadow-runs commits a fate

Depends on: Task 1

Run read-only git commands only (`git log --oneline origin/integration..origin/ironbelly/shadow-runs`, `git cherry`, `git show --stat`, `git ls-tree`, `git diff` between each commit's blob and `origin/integration`). The 13 commits are `9874d63fb`, `c2e3347d3`, `792cf8c52`, `50d4d2b9d`, `ad8f57560`, `f33c467b8`, `6a148a1ec`, `80f8f73fa`, `7f87ad9f7`, `9a8149af3`, `bccc449dc`, `58f8b9857`, `8994079e8` (re-derive the list; the count and the hashes are volatile, and a different count is reported, not forced to 13). Write `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md` with one row per commit: hash, subject, files added or modified, count identical in integration, count differing, count missing, fate (`landed under another hash`, `needs a PR`, or `proposed drop, awaiting owner's typed go`), and the evidence (the integration commit such as the PR 581 or 582 squash that carries it). For each differing file say whether integration is newer or the shadow-runs copy is older, from a per-file diff. List every missing path (about 34 across `f33c467b8`, `6a148a1ec` and `58f8b9857`, among them the `TASK-WF-blockerStage3-20261116-030158` package) under its commit.

Acceptance criteria:
- `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md` has exactly one row for each commit that `git log origin/integration..origin/ironbelly/shadow-runs` prints, each with a fate drawn from the three allowed values and a named evidence commit or path list.
- Every path counted as missing is listed by name under its commit, and every differing file has an integration-newer or shadow-runs-older note.
- No branch, ref or file in the repo was changed by this task: `git branch -a` and `git worktree list` match `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-before.txt`.
Global constraints: ## Constraints

- Allowed changed files: `tests/cli/reflect/test_panel_contract_lint.py` (extend; no new test file, because that file already covers the contract versions), `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, and this package under `.dev/tasks/`. Total diff under 250 changed lines.
- Edit `src/superclaude/` only, never `.claude/` (not needed here: no source change is planned).
- Read-only on git history: no deletion, move, rebase, cherry-pick or merge of any worktree, branch or of the 13 commits. A "drop" fate is only proposed in the record and waits for the owner's typed go.
- No GitHub write (comment, label, edit, close), no push, no `/sc:pr-submit`: posting the record on issues 997 and 992 and opening the pull request need the owner's typed go in chat and are not part of this plan. Every `gh` read passes `--repo IronbellyOrg/IronClaude`.
- Do not change `tests/cli/reflect/test_verdict_mapping.py`, the reflect contract fields, the tier file or panel templates, and do not comment on or link issue 890 or 550.
- If the G-A gate fails on clean integration, record the failing test ids in the record and stop fixing: fixing is out of scope.
Start sha: f3b547a1f1833f8f520e703796f91a2c63ad8ad5
Diff against the start snapshot: Product diff is empty by design: Task 3 runs read-only git commands and writes one evidence file. New untracked file (read it in full): /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md. Supporting file for the third AC (written by the orchestrator, read it): /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt, next to /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-before.txt. The repo is /home/coder/workspaces/worktrees/IronClaude/issue-997; use read-only git commands (git -C <repo> log, diff-tree, ls-tree, rev-parse, cherry) to spot-check the file's counts and the missing and differing lists yourself. In this task './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/. Codegraph context: index_state: fresh, checked_at: 2026-12-02T04:18:40Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-997; call codegraph only when index_state: fresh, never to widen scope. Q2b: no source symbol changed, so no dependents list.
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
