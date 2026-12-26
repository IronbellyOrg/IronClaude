7bd0a5188b0b02a3bdf1851cd6fdbb0066c6ca28
Review one task for spec compliance.

Task brief: Task T1 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-233905/TASK-WF-remediationSourc-20261225-233905.md (heading "## Task 1: Save the output of the short selection before any change"). Task text: "Run the short selection named in Constraints on the unchanged checkout and save its full output, followed by a line with its exit code, to ./artifacts/t1-baseline-before.log. Change no tracked file. This is the short failing command that the repair must turn green (source section "Acceptance": before the change it gives 2 failed, 1 passed)." Acceptance criteria: T1.AC1 "./artifacts/t1-baseline-before.log exists and its pytest result line reads 2 failed, 1 passed; the two failed tests are tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases and tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids." T1.AC2 "The log ends with a line giving exit code 1." T1.AC3 "`git status --short` shows no tracked file changed." Paths starting with ./ are relative to the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-233905/.
Global constraints: The "## Constraints" section of the plan file named above (lines 17-27); read it there.
Start sha: 7bd0a5188b0b02a3bdf1851cd6fdbb0066c6ca28
Diff against the start snapshot: No tracked file differs from the start snapshot. One new untracked file is the whole change; its full contents are the diff, read it: /home/coder/workspaces/worktrees/IronClaude/issue-1903/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-233905/artifacts/t1-baseline-before.log (26 lines). Output of `git status --short` after the task: six lines, all starting with `??` (untracked folders under .dev/), no line for a tracked file. Codegraph context: index_state: fresh; checked_at: 2026-12-25T23:55:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1903; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1903; call codegraph only when index_state: fresh, never to widen scope; the task changed no symbol, so there are no dependents to list.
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
