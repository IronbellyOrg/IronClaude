ddcc45831bf19edfd636bb43415167d1eb70ef88
Review one task for spec compliance.

Task brief: Task 7: Update the cap in the watcher design. In `docs/designs/issue-watcher.md` change the cap from 6 to 50 at line 380 (budget table, "day cap 6 per rolling 24 h"), line 507 (defaults table, "Day cap | 6 in (now − 24 h, now]"), line 823 ("day cap | 6 per rolling 24 h") and line 794 (the `test_acceptance_property` row: the set becomes {1, 2, 49, 50, 51, 99} and "exactly min(N, 6)" becomes "exactly min(N, 50)").
Acceptance criteria: T7.AC1: No remaining statement in the file gives the day cap as 6; `grep -n "day cap" docs/designs/issue-watcher.md` shows only 50 or numberless mentions. T7.AC2: The row at line 794 matches the acceptance test parametrization from Task 4.
Global constraints: Change the one production constant only (done in Task 1). Do not rescale unrelated sixes. Edit nothing under `.claude/`. (Implementer note: in the line-794 row the clause "after +24 h one more per cycle" was reworded to "after +24 h the freed slots launch min(N − 50, 50) more", because Task 4 found that, with the 10-candidate rotation, a freed slot can be used a few cycles late, so the test asserts the day's total and not one launch per cycle. Judge whether this wording is correct against `tests/issue_watch/test_cycle.py` `test_acceptance_property`.)
Start sha: ddcc45831bf19edfd636bb43415167d1eb70ef88
Diff against the start snapshot: run `git diff ddcc45831bf19edfd636bb43415167d1eb70ef88 -- docs/ src/ tests/` in /home/coder/workspaces/worktrees/IronClaude/issue-1013 (it changes four lines of `docs/designs/issue-watcher.md`: 380, 507, 794, 823).
Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:33:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1013; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1013. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (documentation only).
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
