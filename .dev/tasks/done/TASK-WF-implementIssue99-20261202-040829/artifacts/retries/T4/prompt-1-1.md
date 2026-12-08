d7cd0b3595be184d0ceaf1df9f2ef56c83e7a57c
Review one task for spec compliance.

Task brief: ## Task 4: Mark each file issue 890 reports lost as found or lost

Depends on: Task 1

Search for the two reported files `.dev/eval-workspaces/tasklist-review-panel/20261116-stronger-panel/EXPERIMENT-REPORT.md` and `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/results/stronger-panel/lenses/lenses-wonsol.json`, and for the folders `scoring-stronger*` and `runs-stronger*`. Search in all of these, read-only: the current checkout and the Coordinator worktree on disk (`/home/coder/workspaces/worktrees/IronClaude/`), every branch and tag (`git log --all --oneline -- <path>` and `git ls-tree -r` on `origin/ironbelly/eval-tasklist-review-panel` and `origin/ironbelly/shadow-runs`), and the `.dev/eval-workspaces/` folders of other worktrees. Read the merged remediation plan (PR 1014) and the local-only marks (PR 1033) through `gh pr view` with `--repo IronbellyOrg/IronClaude` and link them; do not comment on 890. Write `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/890-lost-files.md` with one row per file or folder: path, found or lost, where it was found (path and ref) or the list of places searched when lost.

Acceptance criteria:
- `/home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/890-lost-files.md` marks each of the two files and each of the two folder patterns `found` or `lost`; every `lost` row lists the locations and git commands that were searched (negative evidence), and every `found` row names the ref or path.
- The file links PR 1014 and PR 1033 and states that no comment was made on issue 890.
- Nothing was copied, restored or deleted: `git status --short` shows no changes outside `.dev/tasks/` and the files this plan allows.
Global constraints: ## Constraints

- Allowed changed files: `tests/cli/reflect/test_panel_contract_lint.py` (extend; no new test file, because that file already covers the contract versions), `.dev/research/review-panel-unify/rp-1-baseline-and-evidence-accounting.md`, and this package under `.dev/tasks/`. Total diff under 250 changed lines.
- Edit `src/superclaude/` only, never `.claude/` (not needed here: no source change is planned).
- Read-only on git history: no deletion, move, rebase, cherry-pick or merge of any worktree, branch or of the 13 commits. A "drop" fate is only proposed in the record and waits for the owner's typed go.
- No GitHub write (comment, label, edit, close), no push, no `/sc:pr-submit`: posting the record on issues 997 and 992 and opening the pull request need the owner's typed go in chat and are not part of this plan. Every `gh` read passes `--repo IronbellyOrg/IronClaude`.
- Do not change `tests/cli/reflect/test_verdict_mapping.py`, the reflect contract fields, the tier file or panel templates, and do not comment on or link issue 890 or 550.
- If the G-A gate fails on clean integration, record the failing test ids in the record and stop fixing: fixing is out of scope.
Start sha: d7cd0b3595be184d0ceaf1df9f2ef56c83e7a57c
Diff against the start snapshot: Product diff is empty by design: Task 4 runs read-only searches and writes one evidence file. New untracked file (read it in full): /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/890-lost-files.md. The repo is /home/coder/workspaces/worktrees/IronClaude/issue-997. Git status outside .dev/tasks now: only tests/cli/reflect/test_panel_contract_lint.py modified (Task 2, allowed) plus untracked .dev/ folders. In this task './artifacts/' means /home/coder/workspaces/worktrees/IronClaude/issue-997/.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/. Codegraph context: index_state: fresh, checked_at: 2026-12-02T04:18:40Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-997; call codegraph only when index_state: fresh, never to widen scope. Q2b: no source symbol changed, so no dependents list. Use Read, Grep and Glob (and Bash only if your tool list has it) to spot-check the searches, for example that the listed paths and folder patterns are absent on disk.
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
