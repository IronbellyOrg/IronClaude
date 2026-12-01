78476d5558a27255e294e15c554a6ee1e21079b2
Review one task for spec compliance.

Task brief: Task 1: Change `DAY_CAP` from 6 to 50 in cycle.py. In `src/superclaude/cli/issue_watch/cycle.py` change line 36 `DAY_CAP = 6` to `DAY_CAP = 50`. Its only consumer is `_day_cap_reached` (line 943), which both admission checks (the `day_cap` skips near lines 1134 and 1301) call; keep those untouched. Acceptance criteria: T1.AC1: `DAY_CAP` equals 50 and the diff of `src/` is that single line; `record.py`, `audit.py`, `cli.py` and `dispatch.py` are unchanged. T1.AC2: `DAY_CAP_WINDOW` in `src/superclaude/cli/issue_watch/record.py` is still `timedelta(hours=24)`.
Global constraints: Change the one production constant only. Do not add a setting, do not touch the rolling-window or counting logic (`DAY_CAP_WINDOW` and `day_cap_count` in `src/superclaude/cli/issue_watch/record.py`), the one-launch-per-cycle limit (`MAX_LAUNCHES_PER_CYCLE`), the 10-candidate budget (`MAX_CANDIDATES`), approval checks, status output or the `day_cap` skip reason. Test expectations stay literal (49, 50, 51); never derive an expected ceiling from `cycle.DAY_CAP`. Edit nothing under `.claude/`.
Start sha: 78476d5558a27255e294e15c554a6ee1e21079b2
Diff against the start snapshot: (run `git diff 78476d5558a27255e294e15c554a6ee1e21079b2 -- src/` in /home/coder/workspaces/worktrees/IronClaude/issue-1013)
--- a/src/superclaude/cli/issue_watch/cycle.py
+++ b/src/superclaude/cli/issue_watch/cycle.py
@@ -33,7 +33,7 @@
 MAX_CANDIDATES = 10
 MAX_LAUNCHES_PER_CYCLE = 1
-DAY_CAP = 6
+DAY_CAP = 50
 GH_TIMEOUT_S = 20.0
Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:33:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1013; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1013. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: `_day_cap_reached` (cycle.py:943, reads DAY_CAP at :952) with callers `_examine` (cycle.py:1133) and `_launch` (cycle.py:1300); `dispatch.py:27` mentions DAY_CAP in a docstring only.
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
