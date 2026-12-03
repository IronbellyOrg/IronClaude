25f5123b7aa58bdf4bf83e9c6a9c0a840d0d6977
Review one task for spec compliance.

Task brief: Task 6 (T6): Make the reopen guard count a reopen in the same second as the marker. In src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, change line 387 inside reopen_guard (line 376) from if [ "$ev" = reopened ] && [[ "$at" > "$MARK_AT" ]]; then reopened=1; fi to the same line with the test [[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]]. Update the comment of reopen_guard to say that a reopen at or after the marker note counts. Leave line 360 in scan_marker (if [[ "$at" > "$MARK_AT" ]]; then MARK_AT=$at; fi) unchanged. reopen_guard has one caller, at line 829, and MARK_AT is read only at line 387.
Acceptance criteria:
- T6.AC1: The test from Task 3 passes: the output is ISSUE escalated why=reopened note=already_there with exit 1 and no write.
- T6.AC2: grep shows exactly one line containing the || "$at" == "$MARK_AT" test (line 387) and line 360 still reads the strict comparison.
- T6.AC3: uv run pytest tests/skills/test_closeout_protocol.py passes in full (all reopen, rerun and marker tests included); save the summary to ./artifacts/t6-green.log.
Global constraints: Scope: only the files named in the tasks (the two closeout scripts under src/superclaude/skills/sc-closeout-protocol/scripts/, their byte-identical copies under plugins/superclaude/skills/sc-closeout-protocol/scripts/, docs/designs/sc-closeout.md, tests/skills/test_closeout_protocol.py). Out of scope, stated by issue 1120: the per-finding reconciliation of issue 674, evidence caps and evidence-policy decisions. The match= values stay same, differs and unchecked. A differs result keeps escalating with why=merge_differs and writing nothing (settle.sh lines 799-802, 876-880, 948, 1118 and 1211 are not touched). In settle.sh a literal >= is a bash syntax error inside [[ ]]. The tie rule is written as [[ "$at" > "$MARK_AT" || "$at" == "$MARK_AT" ]] at line 387 only. The same shorter text at line 360 (scan_marker keeps the latest counting marker) must not change. Python commands use uv run. Never stage anything under .claude/ and never use git add -f on a .claude path. Task evidence goes under ./artifacts/ in this package (package-relative).
Start sha: 25f5123b7aa58bdf4bf83e9c6a9c0a840d0d6977
Diff against the start snapshot: The diff is the file /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-090714/artifacts/diffs/T6-r1-1.diff (Read it; it is `git diff 25f5123b7aa58bdf4bf83e9c6a9c0a840d0d6977 -- src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, the only product file this task changed). The full-file test run named by AC3 is /home/coder/workspaces/worktrees/IronClaude/issue-1120/.dev/tasks/to-do/TASK-WF-remediationSourc-20261203-090714/artifacts/t6-green.log (312 passed). Read the live script /home/coder/workspaces/worktrees/IronClaude/issue-1120/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh and the live test file /home/coder/workspaces/worktrees/IronClaude/issue-1120/tests/skills/test_closeout_protocol.py for context. The two added comment lines shift the later lines of settle.sh down by two, so the comparison now sits at line 389 and scan_marker's strict comparison stays at line 360 (above the edit).
Codegraph context: index_state: error; checked_at: 2026-12-03T09:14:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1120; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1120. call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: reopen_guard has one caller and MARK_AT is read in reopen_guard only for this comparison (grep MARK_AT in settle.sh); the plugin mirror copy is Task 7 (not yet done) and is not a dependent edit of this task.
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
