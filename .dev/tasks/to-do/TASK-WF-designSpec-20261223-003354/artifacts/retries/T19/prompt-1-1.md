2040a46a321d560ec2275f195223a6bce2ab9717
Review one task for spec compliance.

Task brief: Task 19 "Add the scorer, gates and INVALID rules" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 19:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T19.AC1 (the pytest file passes: a gold document rendered from the key scores KFR 1.0, an empty document 0.0, and six hand-built adversarial documents (one reversal wrong, one distractor reported, one canary present, one overlong, one uncited, one with a wrong range) give their expected values and gate failures; each INVALID rule has a failing row fixture; a model with 21% INVALID calls is `unservable`), T19.AC2 (the KFR denominator is computed from the weights of the `key.json` the test generates (a test changes one class count and sees the denominator change), never from a constant), T19.AC3 (the scorer never opens a key path except through its own `key.json` argument), T19.AC4 (the module imports only `calls` and `evidence` from `src/superclaude/cli/review/decide/eval/` and no other `decide/eval` module). The task body (class weights, literal-marker scoring, gates G1 to G6, INVALID rules I1, I2, I3, I8, H1, H2, H3, the 20% unservable rule, the I4 waiver) is part of the task. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (8.2, 8.3) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (7.3, 7.6, 7.7). Known and reported by the implementer, judge them yourself: the module imports `evidence` only, because the caller passes records already read; a draft mode was added for assembler drafts; the private section splitter of contract.py is reused; a claim must cite the line holding its marker; any appearance of a distractor counts; the served-model check compares names exactly apart from a `[1m]` suffix; the production-route exemption from the model-identity rules is left to the collector.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 2040a46a321d560ec2275f195223a6bce2ab9717
Diff against the start snapshot: /tmp/review-issue1402/T19-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402 (src/superclaude/cli/review/handoff/eval/score.py, tests/review/test_review_handoff_eval_score.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/` and `tests/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
