2bd33ac4828621d56dd07874f75f7e60076111d9
Review one task for spec compliance.

Task brief: Task 1: Write the run-input record for current integration. Plan: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/TASK-WF-issue1332RunTheE-20261222-190926.md (Task 1 section; read it). Text: Create the folder `.dev/eval-runs/issue-1332-paid-run/` if it is absent, and write `./artifacts/t1-run-inputs.md`. Run `git fetch origin`, then record the output of `git rev-parse HEAD`, `git rev-parse origin/integration`, `git rev-list --count HEAD..origin/integration` (0 means this checkout holds every commit of `origin/integration`), `git diff --stat origin/integration -- src tests` and `git status --short -- src tests`, and the number of entries in `.dev/eval-runs/issue-1332-paid-run/`. The base ref of the scratch worktree is `BASE_REF = "origin/integration"` in `tests/paid/harness.py`, and `changed_files()` in `tests/paid/overlay.py` copies only the difference from the merge-base on top of it, so a checkout behind `origin/integration`, or one with source or test changes, is not a run on current integration. Record which of the seven variables named in Constraints are set in the environment (the command of Task 2 removes them) and the output of `command -v superclaude uv make`. The first line of the record is `ready` only when the rev-list count is 0, both difference outputs are empty and `.dev/eval-runs/issue-1332-paid-run/` is empty; otherwise it is `blocked: <reason>`, and then Task 2 writes only the `not run` file, Tasks 3 and 4 do not start, and Task 5 writes the not-run record.
Acceptance criteria (AC ids):
T1.AC1: `./artifacts/t1-run-inputs.md` exists and holds the three commit outputs, the two difference outputs, the evidence-folder entry count, the list of the seven variables found and the `command -v` result.
T1.AC2: The first line is `ready` or `blocked: <reason>` and agrees with those outputs.
T1.AC3: `.dev/eval-runs/issue-1332-paid-run/` exists and is empty when the first line is `ready`.
T1.AC4: No file outside `./artifacts/` and `.dev/eval-runs/issue-1332-paid-run/` changed.
(`./artifacts/` means the package folder /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/.)

Global constraints: Plan "## Constraints" (read the plan file above, lines 17 to 25). Items: no product code, harness, sweep or assertion is edited; the pass rule is left as it is, the only allowed edit is one docstring sentence in tests/paid/test_terminal_asks_real.py (Task 3); the paid suite is started exactly once and by the coordinator, not by the executing session; a default-cap run means none of seven inherited variables (IRONCLAUDE_PAID_CAP_USD, IRONCLAUDE_PAID_CAP_CALLS, IRONCLAUDE_PAID_ADMIT_USD, IRONCLAUDE_PAID_ADMIT_CALLS, IRONCLAUDE_PAID_MAX_FAILED_CASES, IRONCLAUDE_PAID_SPENT_USD, IRONCLAUDE_PAID_SPENT_CALLS) reaches it; raw run evidence goes to the git-ignored folder `.dev/eval-runs/issue-1332-paid-run/` and is never staged; skipped or errored cases are never a pass; harness side effects under `.claude/` and `.dev/sweeps/` are never staged.
Start sha: 2bd33ac4828621d56dd07874f75f7e60076111d9
Diff against the start snapshot: Files this task created: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/to-do/TASK-WF-issue1332RunTheE-20261222-190926/artifacts/t1-run-inputs.md (new file, read its full contents), and the empty folder /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/eval-runs/issue-1332-paid-run/ (git-ignored, so it has no diff; look at it with the file tools). No tracked file changed: `git diff 2bd33ac4828621d56dd07874f75f7e60076111d9` over src and tests is empty. The executor also appended ledger lines to progress.md and renamed artifacts/codegraph-implement.md to artifacts/codegraph.md (ledger and run state, not task files).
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
