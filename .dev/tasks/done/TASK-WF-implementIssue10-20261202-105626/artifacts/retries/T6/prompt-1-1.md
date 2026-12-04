0038b54fc855b82baf3335e195695a943ea1c2d3
Review one task for spec compliance.

Task brief: Task 6: Run the G-A gate in order and save its output. From the implementing worktree, after rebasing onto `origin/integration`, run in this order and append each command with its output and exit status to ./artifacts/t6-ga.log: `make sync-dev`; `make verify-sync`; `make lint`; `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`; `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py`. The pytest run includes the accepted-contract-version test in `tests/cli/reflect/test_panel_contract_lint.py`. If a command fails, record the exact failing test ids and compare them with the RP-1 record's clean baseline; do not skip a command and do not change source or tests to make it pass. Re-read the state of pull requests 951 and 953 first (`gh pr view N --repo IronbellyOrg/IronClaude --json state`); if one has merged, say so in the log and run on the fresh `origin/integration`. (The package folder is /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/.)
Acceptance criteria:
T6.AC1: ./artifacts/t6-ga.log shows all five commands in the stated order, each with its exit status and the integration commit hash the run used.
T6.AC2: `make sync-dev` and `make verify-sync` show no drift; `make lint` is clean; pytest shows zero failures and zero errors, or every failing test id is listed with its comparison against the RP-1 record.
T6.AC3: The `grep -c` line prints at least 38.
T6.AC4: No file under `.claude/` appears in `git status --short` as staged, and no source or test file changed.
Global constraints: - The record is the only product file this plan adds or changes. It is new on integration and should stay near 150 changed lines.
- Evidence commands are read-only: `orca worktree list`, `git branch -a`, `git log`, `git ls-tree`, `gh pr view` and `gh issue view` (each `gh` call passes `--repo IronbellyOrg/IronClaude`). Delete no worktree and no branch. The coordinator already archived and removed issue-549-rpanel, issue-997, issue-695 and issue-998 on 2026-12-02 on the owner's typed instruction; the record states that as completed cleanup.
- Post nothing on any issue. Never touch issues 550, 877, 733, 734 or 890. No Orca `--issue` or `--pr` flags.
- Do not edit `src/superclaude/`, the tier file, panel templates, reflect contract fields, Wave 4R code, `tests/cli/reflect/test_verdict_mapping.py` expectations, or evidence from pull requests 873, 886 and 940. Do not edit the RP-1 record; cite it.
- Where an item depends on an open chain pull request (1075, 1074, 1073, 1072, 1071, 1070, 1068, 1067, 1064), the record writes "waiting for pull request N" and never claims that work as merged or implemented.
- No secrets, tokens or personal data in the record or in the artifacts.

Start sha: 0038b54fc855b82baf3335e195695a943ea1c2d3
Diff against the start snapshot: new untracked file /home/coder/workspaces/worktrees/IronClaude/issue-1011/.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-105626/artifacts/t6-ga.log (read the real current file; it is the whole delivery of this task). Facts the orchestrator states about the rebase wording: the branch HEAD (985291842) already contains `origin/integration` (213dea054) through the merge commit the coordinator made on the branch, so HEAD lacks no commit of `origin/integration` (the log header line shows 0); no rebase was run, because the branch is published as pull request 1076 and a rebase would rewrite published commits and need a force push, which the coordinator forbade ("plain push (no force)"). Check `git status --short` and `git diff --name-only` yourself (read-only) for AC4; `.claude/` is ignored by the repository's gitignore.
Codegraph context: index_state: fresh; checked_at: 2026-12-02T13:16:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1011; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1011. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the task changes no symbol, so there are no dependents.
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
