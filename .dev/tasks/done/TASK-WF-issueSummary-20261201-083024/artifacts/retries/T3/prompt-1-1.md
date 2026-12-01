25b95348d67f72c98bc7fd9227ca45e83c1d5a06
Review one task for spec compliance.

Task brief: Task 3: Rescale the dry-run shadow day-cap test in test_cycle.py. In `tests/issue_watch/test_cycle.py` rewrite `test_a_dry_run_shadow_rotates_and_simulates_the_day_cap__fr019_fr024` (line 4391): create 51 issues (`range(1, 52)`), run 51 dry-run cycles each followed by a 60-second clock advance, expect `would_launch` of 1 to 50 and then `None` (the 51st is over the cap), and expect 50 shadow launch timestamps (`range(50)`). Change the boundary advance from `24 * 3600 - 7 * 60 - 1` to `24 * 3600 - 51 * 60 - 1` so the cycle just before the oldest shadow launch turns 24 hours old is still capped and the next one second later is freed (`would_launch == 1`). Rewrite the final `_decisions` expectation from the real candidate-rotation behaviour with the 10-candidate budget (the last cycle examines at most 10 candidates, not all 51): read the rotation in `cycle.py` and assert a literal list. Keep the byte-identical `dispatch.json` assertions.
Acceptance criteria: T3.AC1: The test passes with `uv run pytest tests/issue_watch/test_cycle.py -k dry_run_shadow`, with the 51st cycle capped, the just-before-24-hours cycle capped and the exactly-24-hours cycle freed. T3.AC2: `dispatch.json` stays byte-identical across all dry runs.
Global constraints: Change the one production constant only (done in Task 1). Do not touch `record.py` counting or window logic or any approval or status logic. Test expectations stay literal (49, 50, 51); never derive an expected ceiling from `cycle.DAY_CAP`. Keep the 10-candidate budget (`MAX_CANDIDATES`). Do not rescale unrelated sixes. `test_acceptance_property` belongs to Task 4 and `test_record.py` to Task 5. Edit nothing under `.claude/`. (Note for the reviewer: the task text says the freed cycle gives `would_launch == 1`; the implementer found by running the test that the freed cycle gives 20 because the capped cycle before it already examined candidates 10 to 19 and candidates are examined least recently considered first (`predicates.eligibility_order(issues, considered)[:MAX_CANDIDATES]`, cycle.py:771; stamps set at cycle.py:1413). Judge whether this is a correct, literal and explained assertion and whether it still proves the freed cycle launches.)
Start sha: 25b95348d67f72c98bc7fd9227ca45e83c1d5a06
Diff against the start snapshot: run `git diff 25b95348d67f72c98bc7fd9227ca45e83c1d5a06 -- tests/ src/` in /home/coder/workspaces/worktrees/IronClaude/issue-1013 (it changes only the one test in `tests/issue_watch/test_cycle.py`: 51 issues and cycles, `would == [*range(1, 51), None]`, literal `_decisions` list `(51, *range(1, 10))`, 50 shadow timestamps, boundary advance `24 * 3600 - 51 * 60 - 1`, and `freed.would_launch == 20` with a comment).
Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:33:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1013; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1013. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (test-only change).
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
