6885602923405a65aa7eaa2204216df5e9ebaf0d
Review one task for spec compliance.

Task brief: Task 1: Write the one-Run versus many-Runs comparison and the decision record. Create `.dev/issues/755/run-policy-comparison.md` from `.dev/issues/755/run-policy-debate/merged-recommendation.md`. It holds a short table comparing one Run per project against many Runs on: where a worker's question is read, what `consumer_fenced` does, what the sweep and the Run ledger can see, cost of switching with `run-use`, and risk of a second Run created by mistake. It also covers, for one Run: one inbox and one wait for every worker, the one-wait-per-inbox rule holding, a simple sweep, one `run-use` on restart; and the risks, each with a mitigation: one inbox mixing unrelated work, a fenced or stuck consumer blocking everything, shared message batches letting a slow handler delay all, per-task history and objective blurring, and a large Run being harder to close or archive. For many Runs it covers the gains (isolation, a clear per-task record) and the losses (the one-bound-Run limit leaving inboxes unread). The mitigations include a per-Task naming convention, per-task report directories, consumer recovery after a fence, a rollover rule, and, for the shared-batch delay, the existing rule that the coordinator handles every message of a batch before it acks plus a per-message handling limit after which a slow handler is escalated to the person. It ends with a decision line: the owner answered yes to one Run per project on 2026-12-01 in chat (relayed by the coordinator). Anything not verified (for example whether `run-use` loses queued messages) is labelled UNVERIFIED.
Acceptance criteria:
T1.AC1: `.dev/issues/755/run-policy-comparison.md` exists, holds the comparison table, and labels each unverified cell UNVERIFIED.
T1.AC2: Every risk listed for one Run has its own mitigation line, the shared-batch risk has a mitigation that names batch handling and the per-message limit, and the file covers Task naming, per-task reports, consumer recovery and the rollover rule.
T1.AC3: The file ends with the decision line (one Run per project, answered yes on 2026-12-01) and asks the owner no further question.

Global constraints:
- Change no other contract rule text; the new subsection is the only edit to `src/superclaude/core/WORKER-CONTRACT.md`.
- Edit only `src/superclaude/core/WORKER-CONTRACT.md`, `tests/skills/test_worker_contract.py` and files under `.dev/issues/755/`; never stage or hand-edit anything under `.claude/`.
- No Orca call is made and no Run is created or switched by this plan; the `run-use` test and the owner decision on the three existing Runs stay pending.
- The contract text states only duties a coordinator can follow today. The stray-Run detector, the unread-question age check, a Run-aware `/sc:closeout` and a multi-Run observer are code changes outside this plan; they are recorded in Task 4 as not built and never described in the contract as existing.
- The debate behind the decision is in `.dev/issues/755/run-policy-debate/merged-recommendation.md`; Task 1 and Task 4 take their facts from it and keep its UNVERIFIED labels.

Start sha: 6885602923405a65aa7eaa2204216df5e9ebaf0d

Diff against the start snapshot: New untracked file `.dev/issues/755/run-policy-comparison.md` (absent from the start tree); read its full current contents from disk at that path. Codegraph context: index_state=fresh, checked_at=2026-12-01T06:26:37Z, worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-755, projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-755. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: no symbol definition changed, so there are no dependents outside the touched set.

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
