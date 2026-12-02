b83c2253fb11e476bf0746bc6ec986ebf6baa96c
Review one task for spec compliance.

Task brief: Task 7: Pin the guide wording and launch output in the guide and launch-prompt tests. In `tests/core/test_how_we_work_routing_table.py` add guide checks for the six rules, the three human-fallback reasons and the no-supervision sentence, with MUST-to-may and clause-removal negative cases on a patched copy, without changing the routing-table structure checks. For each in-repo builder named in `./artifacts/launch-surface.md` add or extend its output test so it asserts the generated prompt contains the block from Task 5; if the artifact records no in-repo builder, add no launch test and keep the recorded gap as the only claim. Run the project gates and write their output to `./artifacts/gates.log`: `uv run pytest`, `make lint`, `make sync-dev`, `make verify-sync`, and `grep -rn 'src/superclaude' src/superclaude/core/HOW-WE-WORK.md src/superclaude/core/WORKER-CONTRACT.md` with every hit justified.
AC ids:
T7.AC1: `uv run pytest tests/skills/test_worker_contract.py tests/core/test_how_we_work_routing_table.py tests/core/test_claude_md_routing_block.py` passes, plus the launch-prompt tests of any in-repo builder.
T7.AC2: `uv run pytest`, `make lint` and `make verify-sync` results are recorded in `./artifacts/gates.log`; failures are listed, not hidden.
T7.AC3: The edited guide and contract contain no new `src/superclaude/` path instruction for agents in other projects.
Global constraints: Text and tests only; no session-discovery command, fixed wait duration, wake-up guarantee, permission-mode behavior or hook is invented. A work-agent brief or issue launch prompt is not a standing-coordinator prompt and must not be edited or tested as launch coverage (`brief.py`, `worker-brief.txt`, `orca_worktree.py`, `launch-prompt.md`). Shipped text uses installed references, never `src/superclaude/` paths.
Start sha: b83c2253fb11e476bf0746bc6ec986ebf6baa96c
Diff against the start snapshot: run `git diff b83c2253fb11e476bf0746bc6ec986ebf6baa96c -- tests/core/test_how_we_work_routing_table.py` (read-only; start sha is a tree). That is the only tracked file changed by this task; the new untracked file is ./artifacts/gates.log in the package /home/coder/workspaces/worktrees/IronClaude/issue-725/.dev/tasks/to-do/TASK-WF-issueSummary-20261202-052131/ . No in-repo coordinator-prompt builder exists (./artifacts/launch-surface.md line 7), so no launch test was added. The orchestrator ran the targeted files (1061 passed). The full `uv run pytest` run (31 minutes) ended `3 failed, 30202 passed`; the 3 failing tests are named in gates.log with the observed causes. Codegraph context: index_state: fresh, checked_at: 2026-12-02T06:03:16Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-725, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-725. Call codegraph only when index_state: fresh, never to widen scope. Q2b: only new test functions and module-level constants were added; no existing symbol changed.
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
