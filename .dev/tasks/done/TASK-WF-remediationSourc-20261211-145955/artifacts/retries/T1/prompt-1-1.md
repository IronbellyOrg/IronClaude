0c6bd042ef22ef1a59eb01d1a61605e065a3a3d3
Review one task for spec compliance.

Task brief: Task 1 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/TASK-WF-remediationSourc-20261211-145955.md ("Task 1: Get the owner's go and add the contract sentences"). Body: Before any other task, ask the owner in chat for a go on two sentences in `src/superclaude/core/WORKER-CONTRACT.md`. If the go is refused or not given, stop the whole plan: no later task runs. With the go, add at the end of the bullet at :150 one sentence that an ask closed as `coverage_excluded` is no longer tracked by the ask net, is not settled and is not a reply; and at the end of the bullet at :157 one sentence that ask coverage leaves out transcripts idle past the sweep window (6 hours by default, which is the window the ask net's own sweep uses) (F11) whose tail is cut with no human reply, unless the sweep matched the transcript to an Orca worker by its tab-map key (a joined worker, or one whose join was declined, stays covered) (F1), and that such a session's unseen ask is closed as `coverage_excluded`. Owner's go (owner go): given in chat on 2026-12-11 at 14:58 UTC with the words "2 sentences are approved - go"; do not ask again, and quote these words and this time in the progress ledger.
AC ids:
- T1.AC1: The owner's go is quoted (time and words) in this package's progress ledger before Task 2 starts.
- T1.AC2: The two sentences end the bullets at :150 and :157; the sentence "exits 0 when there is an unrelayed ask, when ask coverage is unknown or when the scan failed, and exits 1 only when a complete scan found nothing" is unchanged.
- T1.AC3: (F2) `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_coordinator_startup_contract.py tests/skills/test_confirmation_channels.py tests/issue_pipeline/test_brief.py -q` passes; these four files pin the contract wording (all four exist at this checkout).
The ledger is /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/progress.md (the go is the `T1: Ruling:` line, line 4); the test log is ./artifacts/t1-test.log in the same package folder (`1440 passed in 18.54s`, `rc=0`).
Global constraints: Constraints of the plan: (1) Work on a branch based on origin/integration (1ec4832c7); every line number below is from that commit. (2) Follow `.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md` for the stale rule (its Amendment section) and the `coverage_excluded` closing; its relay-job parts (`RELAY_SEND`, `is_relay_job`, net.py, probes.py) are out of scope. (3) The precheck exit rule in `src/superclaude/core/WORKER-CONTRACT.md:157` stays word for word; `TRANSCRIPT_TAIL` stays 4 MiB; Run discovery (`relay.discover_project_run`) is not changed; Orca-joined rows, and transcripts the join code matched to an Orca worker's tab-map key but left unjoined (`joins.left`), are never excluded as stale (F1). (4) Edit only the files named in the tasks: the five source files under `src/superclaude/`, the contract, and the tests under `tests/sweep/` and `tests/asks/`; never stage `.claude/` paths. (5) Python runs through UV only (`uv run pytest ...`, `uv run ruff check ...`).
Start sha: 0c6bd042ef22ef1a59eb01d1a61605e065a3a3d3
Diff against the start snapshot: git diff 0c6bd042ef22ef1a59eb01d1a61605e065a3a3d3 -- src/superclaude/core/WORKER-CONTRACT.md (the only product file this task touched), in the checkout /home/coder/workspaces/worktrees/IronClaude/issue-1285:

The exact `git diff 0c6bd042ef22ef1a59eb01d1a61605e065a3a3d3 -- src/superclaude/core/WORKER-CONTRACT.md` output (21 lines, 3 lines of context) is saved byte for byte at /home/coder/workspaces/worktrees/IronClaude/issue-1285/.dev/tasks/to-do/TASK-WF-remediationSourc-20261211-145955/artifacts/t1.diff ; Read it. It changes exactly two lines of the file: line 150 (the bullet "What counts as answered", one sentence appended) and line 157 (the bullet "The precheck never reads a failure as nothing to relay", one sentence appended). The changed lines can also be read in place in the file.

Codegraph context: index_state: fresh; checked_at: 2026-12-11T15:03:55Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1285; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1285. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the diff changes prose in a Markdown file and no symbol, so there are no dependents to list; the contract is read by the tests named in T1.AC3.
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
