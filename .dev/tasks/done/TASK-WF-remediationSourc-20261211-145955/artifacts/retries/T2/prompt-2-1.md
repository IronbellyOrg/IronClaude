b05b7790c33a1eaee3558166336f76d1b92ff757
Review one task for spec compliance.

Task brief: Task 2 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/TASK-WF-remediationSourc-20261211-145955.md ("Task 2: Add the "excluded" field to the sweep data model"). Body: In `src/superclaude/cli/sweep/models.py` add `ask_coverage_excluded: bool = False` after `ask_coverage_unknown` on `TranscriptTail` (field at :248) and on `SessionRow` (field at :289). It means the row would have been "ask coverage unknown" but is left out of coverage by the stale rule. Fix the comment at :246-247 to say the tail is cut and holds no human reply (as the code at `src/superclaude/cli/sweep/probes.py:978` does), not "no assistant record".
AC ids:
- T2.AC1: Every existing `TranscriptTail(...)` and `SessionRow(...)` call in `src/superclaude/cli/sweep/` and `tests/sweep/` works unchanged and gets the default False.
- T2.AC2: `uv run pytest tests/sweep -q` passes.
The test log is /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/artifacts/t2-test.log (`1097 passed in 9.02s`, `rc=0`).
Global constraints: Constraints of the plan: (1) Work on a branch based on origin/integration (1ec4832c7); every line number below is from that commit. (2) Follow `.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md` for the stale rule (its Amendment section) and the `coverage_excluded` closing; its relay-job parts (`RELAY_SEND`, `is_relay_job`, net.py, probes.py) are out of scope. (3) The precheck exit rule in `src/superclaude/core/WORKER-CONTRACT.md:157` stays word for word; `TRANSCRIPT_TAIL` stays 4 MiB; Run discovery (`relay.discover_project_run`) is not changed; Orca-joined rows, and transcripts the join code matched to an Orca worker's tab-map key but left unjoined (`joins.left`), are never excluded as stale (F1). (4) Edit only the files named in the tasks: the five source files under `src/superclaude/`, the contract, and the tests under `tests/sweep/` and `tests/asks/`; never stage `.claude/` paths. (5) Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).
Start sha: b05b7790c33a1eaee3558166336f76d1b92ff757
Diff against the start snapshot: The exact `git diff b05b7790c33a1eaee3558166336f76d1b92ff757 -- src/superclaude/cli/sweep/models.py` output (the only product file this task touched; WORKER-CONTRACT.md differences belong to Task 1 and are in the start snapshot) is saved byte for byte at /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/artifacts/t2.diff ; Read it.

Codegraph context: index_state: fresh; checked_at: 2026-12-11T15:03:55Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1285; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1285. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the change adds a defaulted field to two frozen dataclasses. Constructors found by Grep: src/superclaude/cli/sweep/probes.py:968 and :990 (TranscriptTail, keyword arguments), src/superclaude/cli/sweep/classify.py:1050 and :1084 (SessionRow, keyword arguments), tests/sweep/test_classify.py:175 and :189, tests/sweep/test_report.py:170, :1321 and :2038, tests/sweep/test_asks.py:393 (TranscriptTail with 8 positional arguments up to project_key), tests/asks/test_asks.py:605. None of them passes more than the fields before the new one positionally.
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
