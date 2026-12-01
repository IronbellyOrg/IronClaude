a20df58ff00c6803e6b60c3f52aaee01c080e04a
Review one task for spec compliance.

Task brief: Task 6: Update the cap in the technical reference. In `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` edit the constants cell at line 1742: change "`DAY_CAP` 6 launches per rolling 24 hours" to 50, and refresh the stale references in that cell to the current locations (`DAY_CAP` at `cycle.py:36`, `_day_cap_reached` at `cycle.py:943`, `DAY_CAP_WINDOW` at `record.py:478`, `day_cap_count` at `record.py:734`). Read the cell first and change only the cap number and these references. Leave line 1504 (it states no number) and the rest of the document alone.
Acceptance criteria: T6.AC1: The cell at line 1742 states 50 launches per rolling 24 hours and its cited line numbers match the files at `origin/integration`. T6.AC2: `git diff` of this file touches only that cell.
Global constraints: Change the one production constant only (done in Task 1). Do not rescale unrelated sixes. The cell's other references (for example `cycle.py:34,736`, `:833-834`, `:47,806-807`) are outside this task and stay as they are. Edit nothing under `.claude/`.
Start sha: a20df58ff00c6803e6b60c3f52aaee01c080e04a
Diff against the start snapshot: run `git diff a20df58ff00c6803e6b60c3f52aaee01c080e04a -- docs/ src/ tests/` in /home/coder/workspaces/worktrees/IronClaude/issue-1013 (it changes one table cell at line 1742 of `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`: "`DAY_CAP` 6 launches per rolling 24 hours (`:36,867-876`; window `DAY_CAP_WINDOW`, `record.py:443`)" became "`DAY_CAP` 50 launches per rolling 24 hours (`:36`; checked by `_day_cap_reached`, `:943-952`; window `DAY_CAP_WINDOW`, `record.py:478`, counted by `day_cap_count`, `record.py:734`)").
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
