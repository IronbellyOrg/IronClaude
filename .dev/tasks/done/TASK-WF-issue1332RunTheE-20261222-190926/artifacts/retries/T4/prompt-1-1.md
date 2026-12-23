954bdd2d0bcfa3177280af1ebf522a5ea31c7f53
Review one task for spec compliance.

Task brief: Task 4: Run the free tests of tests/paid without the paid switches. Plan: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/TASK-WF-issue1332RunTheE-20261222-190926.md (Task 4 section, lines 80 to 92; read it). Covers REQ-1332001. Text: from the repository root run `env -u IRONCLAUDE_PAID_RUN uv run pytest tests/paid -q -p no:cacheprovider` (no `--paid-run` option, so `pytest_collection_modifyitems` in `tests/conftest.py` skips every `paid_real` case) and save its output to `./artifacts/t4-free-tests.log`, ending with the line `exit status: <n>`. The files with tests are tests/paid/test_harness.py, tests/paid/test_budget.py and tests/paid/test_gate_canary.py; the canary and the seven real cases are skipped, not exercised (docs/developer-guide/paid-tests.md, "What you can run for free"). Do not edit any test to make it pass: when a free test fails, the log keeps the failure and Task 5 reports it.
Acceptance criteria (AC ids):
T4.AC1: `./artifacts/t4-free-tests.log` exists, ends with pytest's summary line (the number passed and the number skipped) and the line `exit status: <n>`.
T4.AC2: The log is not described anywhere as live proof of C1, C2, C4, C5 or C6: the skipped paid cases are counted as skipped.
T4.AC3: `tests/paid/test_harness.py`, `tests/paid/test_budget.py`, `tests/paid/test_gate_canary.py` and `tests/conftest.py` are unchanged.
(`./artifacts/` means the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/.)

Global constraints: Plan "## Constraints" (read the plan file above, lines 17 to 25). Items: no product code, harness, sweep or assertion is edited, the pass rule is left as it is, and the only edit the plan allows is one docstring sentence in tests/paid/test_terminal_asks_real.py (Task 3, already done and reviewed); the paid suite is started exactly once and by the coordinator; skipped or errored cases are never a pass, and a green free-test run with the paid cases skipped is never reported as live proof; raw run evidence goes to the git-ignored folder `.dev/eval-runs/issue-1332-paid-run/` and is never staged.
Start sha: 954bdd2d0bcfa3177280af1ebf522a5ea31c7f53
Diff against the start snapshot: Files this task created: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t4-free-tests.log (new file; read it in full; it holds pytest's output and the last line `exit status: 0`). `git diff 954bdd2d0bcfa3177280af1ebf522a5ea31c7f53 -- tests` is empty (run it yourself; the Task 3 docstring edit is already part of the start snapshot). The executor appended ledger lines to progress.md (ledger, not a task file). Because the task asks for a log and not a passing suite, judge the criteria above only.
Codegraph context: index_state: fresh; checked_at: 2026-12-22T19:12:54Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1332; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1332. call codegraph only when index_state: fresh, never to widen scope. Q2b: this task changed no symbol, so no dependents were listed (Grep/Read floor).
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
