70089a032dd4b883f315095e23770390dfebf336
Review one task for spec compliance.

Task brief: Task 23 "Add the eval runner with fakes and the eval-only switches" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 23:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T23.AC1 (the pytest file passes in fake mode: a unit runs end to end on a small synthetic case; an arm with a substituted fake served model makes the call INVALID by I3 and it is excluded and listed; labels are random per run; concurrency never exceeds 3; a canary written to an infra file moves it to `quarantine/` and marks the call `leak`), T23.AC2 (a refusal test per switch: `accept --no-fallback` and `round open --resolution-file` called through `CliRunner` without the eval-runner mark exit 2 with the stated guard text), T23.AC3 (a test asserts `runner.py` imports only the five allowed `decide/eval` modules, and that the skill folder and brief files (once they exist) contain none of the two switch strings nor `--eval-run`; until Task 27 exists the test skips that part with a reason), T23.AC4 (`uv run pytest tests/skills/test_model_alias_policy.py -v` passes), T23.AC5 (`git diff --stat` shows no change under `src/superclaude/cli/review/decide/eval/`), T23.AC6 (start state: none, reads no runtime id at start: src/superclaude/cli/review/__init__.py:19). The task body is part of the task. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (8.1, 8.2 and the test seam rule) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (7.2, 7.5, 7.6). Known and reported, judge them yourself: engine.py and publish.py (this package's own files) gained an `arm` resolution parameter, a fourth seat id and a `required_lenses` helper so arms of 2 to 4 seats work; the assembler's own model family may review in an eval arm, because the arm is the seating under test; `--no-fallback` keeps the same-model retry and the repair turn; the runner writes a per-run roles file that marks every model proven, with placeholder agent files; prompts are pasted whole with no tools; the runner leaves the score empty for Task 24 and does not wire the judge; stages that test only the summarizer or only the assembler are not supported yet; real mode has never run.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 70089a032dd4b883f315095e23770390dfebf336
Diff against the start snapshot: /tmp/review-issue1402/T23-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402 (src/superclaude/cli/review/handoff/eval/runner.py, handoff_cmd.py, handoff/engine.py, handoff/publish.py, tests/review/test_review_handoff_eval_runner.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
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
