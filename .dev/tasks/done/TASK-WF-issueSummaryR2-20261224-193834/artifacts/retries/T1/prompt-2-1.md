0653c7d2190673fd042ae776fb3d41ddd320f974
Review one task for spec compliance.

Task brief: Task T1 of the plan at /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/TASK-WF-issueSummaryR2-20261224-193834.md, section "## Task 1: Keep GLM and doubled large models out of panel resolution" (read that section: its text is the brief). Its AC ids are the bullets under its "Acceptance criteria:" in order: T1.AC1 to T1.AC6.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: 0653c7d2190673fd042ae776fb3d41ddd320f974
Diff against the start snapshot: read the whole file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t1-review.diff
Codegraph context: index_state: fresh; checked_at: 2026-12-24T20:05:25Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1717; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1717. call codegraph only when index_state: fresh, never to widen scope. Dependents of resolve/resolve_slot not in the diff: src/superclaude/cli/review/grader_select.py (shipping_figures, select_grader), src/superclaude/cli/review/decide/pipeline/resolve.py, src/superclaude/cli/review/panel_cmd.py.
Delta diff from the previous reviewed tree (empty on the first review): read the file /home/coder/workspaces/worktrees/IronClaude/issue-1717/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261224-193834/artifacts/t1-delta.diff (the other change since that tree is `make sync-dev`, which updated the untracked development copies under `.claude/`)
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-decide-protocol/panels/golden-resolution.json:9 anchor="Edit under `src/superclaude/`, then run `make sync-dev`" chk=n,n,n,y family=sync-dev-not-run fix=run `make sync-dev` and stage nothing under `.claude/` covers="Edit under `src/superclaude/`, then run `make sync-dev`; never stage anything under `.claude/`." first=A1 origin=new: The saved Decide panel results were rewritten under `src/`, but the development copy under `.claude/` is still the version from before this task.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/panel.py:621 anchor=src/superclaude/cli/review/panel.py:711 chk=n,y,n,n family=docstring-overclaim fix=say that a seat emptied by these rules raises ExclusionExhausted, and a seat with no available model at all still raises NoModelAvailable first=A1 origin=new: The description of `resolve` says that without a caller exclusion "any seat that cannot be filled raises ExclusionExhausted". A tier with no available model and no stand-in raises NoModelAvailable.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/review/panel.py:550, src/superclaude/cli/review/panel.py:552, src/superclaude/cli/review/panel.py:575, src/superclaude/cli/review/panel.py:622, src/superclaude/cli/review/panel.py:623, src/superclaude/cli/review/panel.py:712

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
