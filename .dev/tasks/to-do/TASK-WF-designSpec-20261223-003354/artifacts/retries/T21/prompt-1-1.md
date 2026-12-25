45fe8ccb38b9ba0fe9e920d556b31aa1408e7b8b
Review one task for spec compliance.

Task brief: Task 21 "Add the study freeze and verify" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 21:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T21.AC1 (the pytest file passes: freezing, then editing `score.py`, `safety.py`, `contract.py`, the scanner, a brief, `chunk-summary.schema.json` or a case file, makes `verify_study` fail; a `final` freeze over changed `Budget` limits differs from the `preliminary` one and `verify_study` fails on the old one; a `post-study` freeze fails when any hash other than the roles file differs from the `final` freeze; an arm without a provenance line is refused; `freeze.json` holds no case text and no key), T21.AC2 (the module imports nothing from `src/superclaude/cli/review/decide/eval/freeze.py`). The task body is part of the task. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (8.1, 8.5) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (7.6). Known and reported by the implementer, judge them yourself: controls of kind `control` are accepted with a provenance row and no line; files that later tasks create are resolved by path and fail closed; case files must be named `cases/<letter and two digits>/<name>.json|jsonl` under the private root; one `freeze.json` holds the three kinds; "tiers.json" is read as review-tiers.default.json; a hashed item for the limit defaults in roles.py was added; launcher files are recorded and not compared; the judge prompt, judge.py, report.py and decide/eval/evidence.py are not frozen (an open question already raised to the coordinator; report on it, do not treat adding them as required).
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 45fe8ccb38b9ba0fe9e920d556b31aa1408e7b8b
Diff against the start snapshot: /tmp/review-issue1402/T21-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402 (src/superclaude/cli/review/handoff/eval/freeze.py, tests/review/test_review_handoff_eval_freeze.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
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
