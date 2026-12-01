1fdb8583555475ba4b0a1b86d8e4ee9d3ef23514
Review one task for spec compliance.

Task brief: Task 4: Rescale the acceptance property test in test_cycle.py. In `tests/issue_watch/test_cycle.py` update `test_acceptance_property` (line 4638): change the parametrization `[1, 2, 6, 7, 50, 99]` to `[1, 2, 49, 50, 51, 99]`, the docstring wording to "fifty per rolling day", `capped = min(count, 6)` to `min(count, 50)` and `second_day = min(count - capped, 6)` to `min(count - capped, 50)`. Replace the 48-cycle, `_HALF_HOUR` schedule with 96 cycles per day at a 15-minute step (add a module constant next to `_HALF_HOUR`, same type) in both loops, so more than 50 launch opportunities fit in the day and the first launch is 23.75 hours old at the end of day one. Update the comments to match, and change the final completeness condition `if count <= 12` to `if count <= 100`.
Acceptance criteria: T4.AC1: `uv run pytest tests/issue_watch/test_cycle.py -k acceptance_property` passes for counts 1, 2, 49, 50, 51 and 99: day one launches exactly `min(count, 50)` issues, the rest skip `day_cap`, and day two launches one more per cycle up to `min(count - 50, 50)`. T4.AC2: Count 99 launches all 99 issues across the two days and no launch happens twice for one issue.
Global constraints: Change the one production constant only (done in Task 1). Do not touch `record.py` counting or window logic or any approval or status logic. Test expectations stay literal (49, 50, 51); never derive an expected ceiling from `cycle.DAY_CAP`. Keep the 10-candidate budget (`MAX_CANDIDATES`). Do not rescale unrelated sixes. Edit nothing under `.claude/`. (Notes for the reviewer, from the implementer: (a) `_HALF_HOUR` was only used by this test, so it was renamed to `_QUARTER_HOUR = 15 * 60` instead of adding a second constant and leaving the first unused. (b) Running the first version showed that on day two the first freed slot is not used by the very next cycle for counts 51 and 99: a cycle examines at most 10 candidates, least recently considered first (`predicates.eligibility_order(issues, considered)[:MAX_CANDIDATES]`, cycle.py:771), and the 50 already dispatched issues take part in that rotation, so a launch can come a few cycles late. The per-cycle assertions `(res.launched_issue is not None) == (k < second_day)` and `len(launcher.calls) == capped + min(k + 1, second_day)` were therefore replaced by the end-of-day totals, which are asserted exactly. Judge whether this deviation from "one more per cycle" in T4.AC1 is justified and whether the remaining assertions still prove the rolling window frees slots after 24 hours.)
Start sha: 1fdb8583555475ba4b0a1b86d8e4ee9d3ef23514
Diff against the start snapshot: run `git diff 1fdb8583555475ba4b0a1b86d8e4ee9d3ef23514 -- tests/ src/` in /home/coder/workspaces/worktrees/IronClaude/issue-1013 (it changes only `tests/issue_watch/test_cycle.py`: `_HALF_HOUR` renamed to `_QUARTER_HOUR = 15 * 60`; `test_acceptance_property` with counts `[1, 2, 49, 50, 51, 99]`, docstring "fifty per rolling day", `capped = min(count, 50)`, 96-cycle loops, `second_day = min(count - capped, 50)`, `if count <= 100`, and the day-two per-cycle assertions replaced by end-of-day totals with an explaining comment).
Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:33:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1013; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1013. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (test-only change; `_HALF_HOUR` had no other use in tests/issue_watch).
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
