9b8eee700bfd6abd49bd675a94c4e7baa68b0598
Review one task for spec compliance.

Task brief: ## Task 5: Write the RP-1 record and check scope and non-deletion

Depends on: Task 2, Task 3, Task 4

Create `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` (create the folder). Sections: the G-A definition (the five steps in order and why `make sync-dev` is first: `.gitignore` line 127 is `.claude/*`); the first run (integration commit hash marked volatile, each step's result and the pytest counts from `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/ga-run.log`, the `test_verdict_mapping.py` test count, and the states of PR 953 and PR 951); the contract-version test (the new test name, the existing tests it builds on, and that only `panel_lint_legacy` is a recorded 1.8.0 fixture); the fate table of the 13 commits copied from `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md`; the 890 found or lost table copied from `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/890-lost-files.md`; the deletion check (the before and after `git worktree list` and `git branch -a`, identical); and a "ready to post" summary for issues 997 and 992 written as text only (it is posted only after the owner's typed go). If the gate failed in Task 1, the record states that and lists the failing test ids and says RP-2 onward must use "no new failures against this record".

Acceptance criteria:
- `test -s .dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md` succeeds and the file has the sections named above, with 13 fate rows (or the real count if it differs, reported as such) and a found or lost mark for every 890 item.
- `git worktree list` and `git branch -a` output equals `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-before.txt` content (deletion check recorded in the file).
- `git diff --name-only` plus `git ls-files --others --exclude-standard` lists only `tests/cli/reflect/test_panel_contract_lint.py`, the record file, and paths under `.dev/` (this package and `.dev/issues/997/`); the total diff is under 250 changed lines; nothing under `.claude/` is staged.
Global constraints: ## Constraints

- Allowed changed files: `tests/cli/reflect/test_panel_contract_lint.py` (extend; no new test file, because that file already covers the contract versions), `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, and this package under `.dev/tasks/`. Total diff under 250 changed lines.
- Edit `src/superclaude/` only, never `.claude/` (not needed here: no source change is planned).
- Read-only on git history: no deletion, move, rebase, cherry-pick or merge of any worktree, branch or of the 13 commits. A "drop" fate is only proposed in the record and waits for the owner's typed go.
- No GitHub write (comment, label, edit, close), no push, no `/sc:pr-submit`: posting the record on issues 997 and 992 and opening the pull request need the owner's typed go in chat and are not part of this plan. Every `gh` read passes `--repo IronbellyOrg/IronClaude`.
- Do not change `tests/cli/reflect/test_verdict_mapping.py`, the reflect contract fields, the tier file or panel templates, and do not comment on or link issue 890 or 550.
- If the G-A gate fails on clean integration, record the failing test ids in the record and stop fixing: fixing is out of scope.
Start sha: 9b8eee700bfd6abd49bd675a94c4e7baa68b0598
Diff against the start snapshot: Product diff is empty except Task 2's test (already reviewed). Task 5's delivery: the new untracked file /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md (read it in full). Its sources are in /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/: ga-run.log, deletion-before.txt, deletion-after.txt, shadow-runs-fates.md, 890-lost-files.md. Scope facts at review time: 'git diff --name-only' lists only tests/cli/reflect/test_panel_contract_lint.py (17 added lines, numstat 17 0); untracked non-.dev files: none; staged files under .claude: 0; the record is 94 lines. The worktree and branch lists differ from deletion-before.txt in the three ways the record's section 6 and deletion-after.txt explain (other sessions; verified by gh pr view 1036 and the issue-755 reflog). In this task './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/. Codegraph context: index_state: fresh, checked_at: 2026-12-02T04:18:40Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-997; call codegraph only when index_state: fresh, never to widen scope. Q2b: no source symbol changed. Use Read, Grep and Glob (and Bash only if your tool list has it) to spot-check.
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
