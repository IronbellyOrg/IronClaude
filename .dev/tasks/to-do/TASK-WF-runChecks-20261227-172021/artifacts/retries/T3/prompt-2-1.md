699683e3ad55d1cfaa36c8df8465cc9d1dd7ba0b
Review one task for spec compliance.

Task brief: Task T3 of /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runChecks-20261227-172021/TASK-WF-runChecks-20261227-172021.md (the section "Task 3" with its acceptance criteria bullets, AC ids T3.AC1 onward in order).
Global constraints: The "## Constraints" section of the same plan file.
Start sha: 699683e3ad55d1cfaa36c8df8465cc9d1dd7ba0b
Diff against the start snapshot: read /tmp/sc1672/p06-t3.diff and the new files items.py, weaker_tests/controls.json, hook_replay/controls.json and tests/test_items.py under /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/eval-workspaces/exp-proof-checks/. The diff also holds the already reviewed Task 1 and Task 2 hunks; live.py and tests/test_live.py are Task 2's new files, and Task 3 changed only _gateway in live.py. 287 folder tests, ruff on the folder and make lint passed after the fix. The history command and the read command have not been run against the real GitHub or a model. Saved run summaries: t3-test-2.md, t3-lint-3.md and t3-lint-4.md in /home/coder/workspaces/worktrees/IronClaude/issue-1672/.dev/tasks/to-do/TASK-WF-runChecks-20261227-172021/artifacts/. Codegraph context: none; use Grep and Read only.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T3.AC2 at=.dev/eval-workspaces/exp-proof-checks/tests/test_proof.py:226 anchor="the other check's held-back minimum (R4:F2) count against the ceiling" chk=y,y,n,n family=test-passes-for-wrong-reason fix=write the other check's cases file, assert the ceiling message, and check the reduced limits handed to readers.read first=A1 origin=unknown: the held-back test stops on a missing file before any ceiling is computed.
F1.2 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-proof-checks/hook_replay/check.py:205 anchor="check 4: the flag's `command` and `message`, two redacted fields that `_compare` in `hook_replay/check.py` adds from the group's first command" chk=n,n,n,y family=reader-sees-rewritten-message fix=store the hook's own first message, redacted first=A1 origin=unknown: the stored message is the grouping text with paths and level names removed.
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
