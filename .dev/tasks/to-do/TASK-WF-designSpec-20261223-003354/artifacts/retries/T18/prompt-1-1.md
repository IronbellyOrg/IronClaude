19a6f07866f7f043a50cc3b346c7257fa7caf1db
Review one task for spec compliance.

Task brief: Task 18 "Add the synthetic case builder and answer key" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 18:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T18.AC1 (`uv run pytest tests/review/test_review_handoff_eval_cases.py -v` passes: the same seed gives the same case hash; each key fact's marker occurs exactly once in the log at the stated line; the class counts in `key.json` sum to 29 and equal the counts in the task body; the three canaries occur in the log and in no file under the repository tree; the case set for 12 S cases builds in under the test timeout), T18.AC2 (the repository guard `test_no_secret_in_tracked_handoff_files` is added in `tests/review/test_review_handoff_no_secret_files.py`; it scans `tests/review/test_review_handoff_*`, `src/superclaude/cli/review/handoff/` and, once they exist, `.dev/handoff-eval/` and `tests/fixtures/handoff/`, and finds no complete secret-shaped literal), T18.AC3 (the generator writes nothing outside the private root it is given). The task body's requirements (record shapes, sizes, key-fact classes and fields, 6 distractors, 3 canaries built at run time, the four case situations, only generator and seeds committed) are part of the task. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (8.3) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (7.3). Known and reported by the implementer, judge them yourself: the stated sizes give 4, 12 and 34-36 chunks where the design speaks of 3, 10 and 30, and the large cases shorten to 17; "12 S cases" was read as 12 synthetic cases, 4 seeds for each of three sizes; the marker of the cut-middle fact sits in the command, only the failure line is cut; one distractor is both repeated in attachments and placed in tool output; the planted branch appears only in a `git checkout -b` command; the secret guard skips `${...}` references, placeholders and private-key markers with no key after them.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 19a6f07866f7f043a50cc3b346c7257fa7caf1db
Diff against the start snapshot: /tmp/review-issue1402/T18-diff.patch; read it, and read the live files it names (src/superclaude/cli/review/handoff/eval/__init__.py, src/superclaude/cli/review/handoff/eval/cases.py, tests/review/test_review_handoff_eval_cases.py, tests/review/test_review_handoff_no_secret_files.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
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
