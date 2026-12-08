bc3356c55618ca600d34baf64a18c62a5e4bd910
Review one task for spec compliance.

Task brief: Task 2: Add a `### Run rule` subsection to WORKER-CONTRACT.md. Depends on: Task 1. Edit `src/superclaude/core/WORKER-CONTRACT.md`. Insert a new `### Run rule` subsection in section 4, directly before the `### What the coordinator owes each worker` heading, in the contract's own plain style, using bullets and no checkbox or numbered list. It states, one bullet each: (a) One Run per project is the policy; the coordinator reuses that Run for every worker, dispatch and Task. (b) Before any `task-create` or `worker-start`, and before any `run-create`, the coordinator runs `orca orchestration run-current` and `orca orchestration run-list`. If a Run is bound, it reuses it. If none is bound and `run-list` shows exactly one Run, it binds that Run with `run-use`. If none is bound and `run-list` shows several, it stops and reports to the person. If `run-list` shows none, it runs `run-create` only when the person's instruction in its live conversation names that step, and it records the reason and the new Run id in its run notes. (c) After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`; it never makes a new Run to get past an error such as `consumer_fenced`. (d) A second Run is made only on the owner's decision given in chat, never on the coordinator's own judgement, and not before the owner has recorded that a disposable test showed `run-use` loses no queued messages, that `/sc:closeout` and the observer handle more than one Run, and that one coordinator can hold a live wait on each Run. (e) A rollover to a new Run never happens while the old Run has open workers, because their `worker_done` and `question` messages would go to an inbox no one waits on; it is the owner's decision in chat, and two Runs are never open for new dispatches at once. (f) A fenced or stuck consumer is reported to the person at once and fixed by a `run-use` rebind, not by a new Run. (g) Each open Task title carries its issue number and is unique per issue, because `/sc:closeout` matches a Task by title when it has no dispatch id. (h) A worker or launched agent never runs `run-create` or `run-use` (this extends WC-13). (i) This rule is a duty of the coordinator and no hook blocks a coordinator or a person from running `run-create`, so a breach is found only after the fact. Use no em dash. Source section: "The rule text" of `./source.md`, as amended by the owner's decision and by `.dev/issues/755/run-policy-debate/merged-recommendation.md` (the stray-Run detector, the age check and the cap number are not written into the contract).
Acceptance criteria:
T2.AC1: `src/superclaude/core/WORKER-CONTRACT.md` contains one `### Run rule` heading placed after WC-6 and before `### What the coordinator owes each worker`.
T2.AC2: The subsection names `run-current`, `run-list`, `run-create` and `run-use` and the phrase "one Run per project", and puts the `run-current` and `run-list` checks before any `run-create`.
T2.AC3: `git diff` of the file shows only added lines for this subsection; no other contract line changes.

Global constraints:
- Change no other contract rule text; the new subsection is the only edit to `src/superclaude/core/WORKER-CONTRACT.md`.
- Edit only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and files under `.dev/issues/755/`; never stage or hand-edit anything under `.claude/`.
- No Orca call is made and no Run is created or switched by this plan; the `run-use` test and the owner decision on the three existing Runs stay pending.
- The contract text states only duties a coordinator can follow today. The stray-Run detector, the unread-question age check, a Run-aware `/sc:closeout` and a multi-Run observer are code changes outside this plan; they are recorded in Task 4 as not built and never described in the contract as existing.
- The debate behind the decision is in `.dev/issues/755/run-policy-debate/merged-recommendation.md`; Task 1 and Task 4 take their facts from it and keep its UNVERIFIED labels.

Start sha: bc3356c55618ca600d34baf64a18c62a5e4bd910

Diff against the start snapshot: Run `git diff bc3356c55618ca600d34baf64a18c62a5e4bd910 -- src/superclaude/core/WORKER-CONTRACT.md` (14 added lines, 0 removed, inserted before the `### What the coordinator owes each worker` heading). Codegraph context: index_state=fresh, checked_at=2026-12-01T06:26:37Z, worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-755, projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-755. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the only dependents of the contract text are the parametrized tests in `tests/skills/test_worker_contract.py` (Task 3 edits that file), no code symbol changed.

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
