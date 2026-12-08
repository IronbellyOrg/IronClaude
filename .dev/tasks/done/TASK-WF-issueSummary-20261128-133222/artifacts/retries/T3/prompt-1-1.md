35268c44fe6b793f5ede8385fe318d85f34ee08f
Review one task for spec compliance.

Task brief: ## Task 3: Record the owner's ruling on cursor paging and the fixed templates (decision B)

Decision B (how worker-list paging fits `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py`, which keeps ten exact templates validated by `check_orca_argv`; the current worker-list template has no limit or cursor) was ruled on by the owner on 2026-11-28: option A. Add one narrowly validated read-only worker-list form that takes a cursor (and limit). The ruling and the value rules are recorded in `./artifacts/decision-cursor-paging.md`; the rules copy the cursor checks of `src/superclaude/cli/observe/adapter.py` (non-empty string, no leading `-`, no NUL byte, byte cap, passed as a separate argument) and the page cap and repeated or lost cursor refusal of `src/superclaude/cli/sweep/ledger.py` (`_fetch_workers`). This task is complete when that file exists.

Acceptance criteria:
- `./artifacts/decision-cursor-paging.md` exists, names option A and its date, and lists the exact allowed argument form and value rules.
- No source or test file is changed by this task.

AC ids (source order):
T3.AC1: `./artifacts/decision-cursor-paging.md` exists, names option A and its date, and lists the exact allowed argument form and value rules.
T3.AC2: No source or test file is changed by this task.
Global constraints: - Keep all changes inside `src/superclaude/cli/sweep/` and `tests/sweep/`. Sweep collection stays read-only; permitted-root checks, the outside-root rejection in `_read_contracts` and the ambiguous-contract protections stay as they are.
- Two decisions belonged to the owner; both were ruled on 2026-11-28 in chat and are recorded by Tasks 2 and 3: (A) incomplete transcript-tail evidence may not override a worker proven finished by independent evidence (the answer was Yes to allowing the finished worker to keep its class), and (B) option A of the paging question: add one narrowly validated read-only worker-list cursor form to `ALLOWED_ORCA`, which waives the source's "keep exactly ten templates" line for that one call only.
- Preserve explicit-Run and bound-Run precedence, the saved Run-ledger fallback, the report source header and the separate ledger writer in `src/superclaude/cli/sweep/ledger.py`. Do not replace the collector with the ledger runner.
- Dated figures in the source (99 of 100 unknown, 35 bad paths, 61 overridden matches, 4.6x speed-up) are historical evidence, not a current baseline.
Start sha: 35268c44fe6b793f5ede8385fe318d85f34ee08f
Diff against the start snapshot: 

The diff is empty: the AC are met by a file the plan package already holds (committed in the base commit). Read it: /home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/tasks/to-do/TASK-WF-issueSummary-20261128-133222/artifacts/decision-cursor-paging.md. Cite its path:line (repo-relative: .dev/tasks/to-do/TASK-WF-issueSummary-20261128-133222/artifacts/decision-cursor-paging.md).
Codegraph context: index_state: fresh; checked_at: 2026-11-29T04:09:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-766; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-766. Standing line: call codegraph only when index_state: fresh, never to widen scope. Q2b: no code symbols touched.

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
