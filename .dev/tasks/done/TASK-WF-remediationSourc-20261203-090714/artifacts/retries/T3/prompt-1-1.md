2689f081d0a6a299d5651750defa5ebff9b6ae62
Review one task for spec compliance.

Task brief: Task 3 (T3): Add the failing-first equal-second reopen regression. In tests/skills/test_closeout_protocol.py, next to test_rerun_after_a_reopen_stops_and_writes_nothing (near line 2068, in the section "The marker gate, the reopen guard and the cross-check"), add test_rerun_with_a_reopen_in_the_same_second_as_the_marker_stops_and_writes_nothing. It calls make_world(scratch, comments=[comment(DONE, at=REOPENED_EVENT["created_at"])], timeline=[CLOSED_EVENT, REOPENED_EVENT]) so the counting done marker and the reopened event carry the same createdAt second, runs res = run_issue(scratch), checks _expect_line(res, "ISSUE", 1, why="reopened", note="already_there") and asserts writes(scratch) == [].
Acceptance criteria:
- T3.AC1: Before the settle.sh change the test fails: the real script settles with how=closed_now, exit code 0 and one issue close write (save the output to ./artifacts/t3-red.log).
- T3.AC2: After Task 6 it passes, and test_the_latest_counting_marker_is_the_one_the_guard_uses (a reopen strictly before the latest marker, near line 2265) still passes. (Task 6 has not run yet; judge this criterion only as far as the test as written can satisfy it once settle.sh is fixed. A not-yet-run later task is not a finding. The still-passing check of the older test is run now: see the red log.)
Global constraints: Scope: only the files named in the tasks (the two closeout scripts under src/superclaude/skills/sc-closeout-protocol/scripts/, their byte-identical copies under plugins/superclaude/skills/sc-closeout-protocol/scripts/, docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py). Out of scope, stated by issue 1120: the per-finding reconciliation of issue 674, evidence caps and evidence-policy decisions. Python commands use uv run. Never stage anything under .claude/ and never use git add -f on a .claude path. Task evidence goes under ./artifacts/ in this package (package-relative). (The other plan constraints concern the script text, which this task does not touch.)
Start sha: 2689f081d0a6a299d5651750defa5ebff9b6ae62
Diff against the start snapshot: The diff is the file /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-090714/artifacts/diffs/T3-r1-1.diff (Read it; it is `git diff 2689f081d0a6a299d5651750defa5ebff9b6ae62 -- tests/skills/test_closeout_protocol.py`, the only product file this task changed). The red-run output named by AC1 is /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-090714/artifacts/t3-red.log (it ran this test and the two older reopen tests: 1 failed, 2 passed). Read the live file /home/coder/workspaces/worktrees/IronClaude/issue-1120/tests/skills/test_closeout_protocol.py for context. The script under test is /home/coder/workspaces/worktrees/IronClaude/issue-1120/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh (unchanged).
Codegraph context: index_state: error; checked_at: 2026-12-03T09:14:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1120; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1120. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the task adds one new test function and changes no helper or script.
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
