7c078db5c3bd5416d3157c1620f1601e398c68a2
Review one task for spec compliance.

Task brief: Task 5: Reword cap-specific wording in test_record.py. In `tests/issue_watch/test_record.py` keep the six-entry `six_in_window` fixture and every numeric membership assertion, because they test counting and not the ceiling. Remove the comment text `# at 6 the next issue skips day_cap` on line 1596, and rename `test_ac10_reset_then_a_new_issue_still_hits_the_cap__fr024_fr026` (line 1632) to a name that states what it asserts (the count rises by one after the next `mark_pending`), for example `test_ac10_reset_then_a_new_issue_adds_one_to_the_day_cap_count__fr024_fr026`.
Acceptance criteria: T5.AC1: No comment or test name in `tests/issue_watch/test_record.py` says that six is the cap; every `record.day_cap_count` expected value (6, 7, 5, 3 and the others) is unchanged. T5.AC2: `uv run pytest tests/issue_watch/` passes in full after Tasks 1 to 4 are applied, including `test_cli.py`, `test_audit.py` and `test_slo_helper.py` unmodified.
Global constraints: Change the one production constant only (done in Task 1). Do not touch `record.py` counting or window logic. Test expectations stay literal; never derive an expected ceiling from `cycle.DAY_CAP`. Do not rescale unrelated sixes. Edit nothing under `.claude/`. (Implementer note: the full suite was run once after all edits and gave `3351 passed`; `ruff check tests/issue_watch` passes.)
Start sha: 7c078db5c3bd5416d3157c1620f1601e398c68a2
Diff against the start snapshot: run `git diff 7c078db5c3bd5416d3157c1620f1601e398c68a2 -- tests/ src/` in /home/coder/workspaces/worktrees/IronClaude/issue-1013 (it changes only `tests/issue_watch/test_record.py`: the trailing comment `# at 6 the next issue skips day_cap` removed from the `== 6` assertion, and the test renamed to `test_ac10_reset_then_a_new_issue_adds_one_to_the_day_cap_count__fr024_fr026`).
Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:33:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1013; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1013. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (a test rename; Grep of the old name finds no other reference).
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
