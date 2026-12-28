9dc804740fc144d4dec1862ecfd28617c0087309
Review one task for spec compliance.

Task brief: (AC ids T3.AC1, T3.AC2, T3.AC3, one per acceptance bullet in order; repository root /home/coder/workspaces/worktrees/IronClaude/issue-1774)
## Task 3: Say in the docs that a tracked override is not used

Depends on: Task 2

Update the sentences about the local override in `src/superclaude/skills/sc-pr-submit-protocol/refs/detection-contract.md` (near lines 8-13 and 178-180), `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` (the Wave 1 bullet near line 356) and `src/superclaude/commands/pr-submit.md` (near line 108): the override is used only when git in its folder answers that nothing tracks it, otherwise the shipped contract is used. Then run `make sync-dev`. There is no `plugins/` folder in this checkout, so there is no mirror to change.

Acceptance criteria:
- All four places state the rule; no sentence still says the override is preferred whenever it is present.
- `make verify-sync`, `make lint` and `uv run pytest tests/pr_submit tests/skills tests/commands` pass (`./artifacts/t3-test.md`).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356
Global constraints: ## Constraints

- Every doubt resolves to the shipped contract: tracked, git missing, git error, timeout or no repository.
- No new option or setting, and no weakening of any guard or check.
- The repository is public: tests and published text use inert values and describe the fault in neutral terms.
- Never stage anything under `.claude/` or `.dev/issues/`.
- Known note for the pull request text (M3): the lock writer does not check the probe folder, and no command calls it.
Start sha: 9dc804740fc144d4dec1862ecfd28617c0087309
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1774/.dev/evidence/TASK-WF-part8Source-20261228-201005/t3-r1-1.diff . Codegraph context: index_state: fresh, checked_at 2026-12-28T20:29Z, worktree_root and projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1774; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
