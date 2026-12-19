b231d0c8aee7b26f5940f679a2ea1b0df160212e
Review one task for spec compliance.

Task brief: ## Task 8: Delete the old design and records and update every reference

Delete `.dev/brainstorms/20261210-iteration-clickup-skill/`, replace `docs/designs/sc-iteration-clickup.md` with a short page (purpose, flow, decisions, not built, no names or real ids), update the `/sc:iteration-clickup` row of `src/superclaude/core/HOW-WE-WORK.md` and copy it byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, rewrite the command's entry in `CHANGELOG.md` under Unreleased keeping its heading, and keep `/sc:iteration-clickup` in `src/superclaude/core/WORKER-CONTRACT.md` and in the tests `tests/skills/test_worker_contract.py`, `tests/core/test_how_we_work_routing_table.py` and `tests/recommend/test_routing_refresh.py`.

Depends on: Task 5

Acceptance criteria:
- A search of `src/`, `tests/`, `docs/`, `plugins/` and `CHANGELOG.md` finds no name of a deleted file or module.
- The routing and worker contract tests pass and the two HOW-WE-WORK copies are identical.

Global constraints: - Scripts use the standard library only; run Python with `uv run`. Edit under `src/superclaude/`, then `make sync-dev`; never stage `.claude/` copies.
- The ClickUp token is only read from `CLICKUP_API_TOKEN` and never printed or written. Nothing is ever deleted in ClickUp and logged time is never touched.
- Tests: one per script behaviour that stays; no broken-copy tests and no test per error code (the owner ruled them out). Every id, name and url in a committed file is made up.
- Do not use `docs/designs/sc-iteration-clickup.md` or `.dev/brainstorms/20261210-iteration-clickup-skill/` as guidance; both are deleted by Task 8.
Start sha: b231d0c8aee7b26f5940f679a2ea1b0df160212e
Diff against the start snapshot: The repository is the current working directory (an absolute path is given at the end). The start snapshot is the git tree b231d0c8aee7b26f5940f679a2ea1b0df160212e. Run `git diff b231d0c8aee7b26f5940f679a2ea1b0df160212e -- docs/designs/sc-iteration-clickup.md .dev/brainstorms/20261210-iteration-clickup-skill src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md CHANGELOG.md src/superclaude/core/WORKER-CONTRACT.md` for changed and deleted files, and Read in full every file under those paths that is new (`git status --short -- docs/designs/sc-iteration-clickup.md .dev/brainstorms/20261210-iteration-clickup-skill src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md CHANGELOG.md src/superclaude/core/WORKER-CONTRACT.md` lists them). Read-only commands only. Files that other tasks of the plan own are not part of this task's diff.
Delta diff from the previous reviewed tree (empty on the first review): (judge the whole diff above)
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T8.AC1 at=docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:712 anchor="A search of `src/`, `tests/`, `docs/`, `plugins/` and `CHANGELOG.md` finds no name of a deleted file or module." chk=amiss:y,false:y,harm:n,constraint:n family=stale-deleted-name fix=rewrite the line
F1.2 ac=T8.AC1 at=docs/testing/release/G07-issue-pipeline.md:7 anchor="A search of `src/`, `tests/`, `docs/`, `plugins/` and `CHANGELOG.md` finds no name of a deleted file or module." chk=amiss:y,false:y,harm:n,constraint:n family=stale-deleted-name fix=remove the deleted test file from the list
F2.1 family=stale-deleted-name: docs/designs/sc-iteration-plan.md lines 798 and 1117 named the deleted brainstorm folder (fixed, now points to docs/designs/sc-iteration-clickup.md)
Saved-probe re-check hit locations (may be empty): (none)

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


Repository: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c2
Package: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c2/.dev/tasks/to-do/TASK-WF-source-20261218-233610
