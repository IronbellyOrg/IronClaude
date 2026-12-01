ec45ada54e08be6e34d19655b29a896deb76ae3a
Review one task for spec compliance.

Task brief: Task 2: Rescale the day-cap admission and rearm tests in test_cycle.py. In `tests/issue_watch/test_cycle.py` rescale these tests that seed the store through `_day_cap_entries` (line 3141) to the new ceiling, keeping their one-issue worlds: `test_six_launches_in_the_rolling_day_skip_day_cap__fr024` (line 3159): rename to a fifty-launch name; the three parametrized cases become 50 entries one hour ago, 49 one hour ago plus one one second inside the window, and 50 now, each skipping `day_cap` (ids renamed from the six-names). Add a fourth case: 49 entries in the window launches issue 9 (the 49 boundary), and a fifty-first-over-the-cap expectation stays covered by the skip cases. `test_the_day_cap_window_is_half_open_at_24_hours__fr024` (line 3176): 49 entries one hour ago plus one at exactly 24 hours old; issue 9 launches because only 49 are inside the window. `test_the_consumed_log_counts_toward_the_day_cap__fr024` (line 3187): 49 entries plus one `consumed_log` time skips `day_cap`. `test_the_rearm_leaves_the_day_cap_count_unchanged__b3` (line 5546): seed 48 entries plus the claimed entry, assert count 49 before and 50 after the launch. `test_a_full_day_cap_ends_day_cap_and_the_rearm_is_undone__b3` (line 5560): seed 49 entries plus the claimed entry, assert count 50 before and after. `test_fifty_cycles` (line 4626-4629): change the "no rolling 24 h window holds more than 6 launches" comment and `<= 6` bound to 50.
Acceptance criteria: T2.AC1: The listed tests pass with `uv run pytest tests/issue_watch/test_cycle.py -k "day_cap or rearm or fifty_cycles"`, and the 49-entry cases launch while the 50-entry cases skip `day_cap`. T2.AC2: No expected value is computed from `cycle.DAY_CAP`.
Global constraints: Change the one production constant only (done in Task 1). Do not touch `record.py` counting or window logic. Test expectations stay literal (49, 50, 51); never derive an expected ceiling from `cycle.DAY_CAP`. Do not rescale unrelated sixes (exit code 6, `_numbered_launches` and similar fixtures). The dry-run test (`test_a_dry_run_shadow_rotates_and_simulates_the_day_cap__fr019_fr024`) and `test_acceptance_property` belong to Tasks 3 and 4 and are out of scope for this task. Edit nothing under `.claude/`.
Start sha: ec45ada54e08be6e34d19655b29a896deb76ae3a
Diff against the start snapshot: run `git diff ec45ada54e08be6e34d19655b29a896deb76ae3a -- tests/ src/` in /home/coder/workspaces/worktrees/IronClaude/issue-1013 (it changes only `tests/issue_watch/test_cycle.py`: the renamed parametrized test with ids fifty_in_the_last_day, oldest_one_second_inside_the_window, fifty_now and lists of 50, 49+1 and 50; a new test `test_forty_nine_launches_in_the_rolling_day_still_allow_one_more__fr024`; the half-open test with 49 entries plus one at exactly 24 h; the consumed-log test with 49 entries; the two rearm tests with 48 and 49 seeded entries and counts 49/50 and 50/50; the `test_fifty_cycles` comment and bound changed to 50).
Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:33:33Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1013; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1013. Call codegraph only when index_state: fresh, never to widen scope. Q2b dependents not in the diff: none (test-only change; `_day_cap_entries` at tests/issue_watch/test_cycle.py:3141 is unchanged and used by the changed tests).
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
