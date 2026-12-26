2f84f29fafb7873e43b9ef0fa8d17af32c28e5f2
Review one task for spec compliance.

Task brief: Task 24 "Add the probes, Stage P collector and the eval verb group" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 24:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T24.AC1 (the pytest file passes with fakes: a fake model that is substituted fails P-ID and is excluded and reported, never replaced; a fake with 1 of 3 needle positions fails the summarizer rule; P-BLEED never exceeds 3 concurrent calls; the carry-over rule adopts a combination at a drop of 0.05 and refuses one at 0.06; an arm with `stage_p: false` is skipped; a failed scorer validation stops the study), T24.AC2 (`superclaude review handoff eval --help` lists the actions `cases build`, `combos build`, `freeze`, `verify`, `probe`, `run`, `score`, `report`, and `handoff_cmd.py` imports the eval group lazily, with no top-level import of `handoff/eval`), T24.AC3 (start state: none, reads no runtime id at start: src/superclaude/cli/review/__init__.py:19). The task body is part of the task, including `run --stage 0|pilot|A|B|C|P|D`. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (8.1, 8.5) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (7.3, 7.5, 7.6, 7.7). Tasks 32 to 35 of the plan are the live runs that will use these commands. Known and reported by the implementer, judge them yourself: the production command cannot be told which reviewers to use, so most combinations cannot be seated for Stage P; the runner still pastes the whole reduced log into reviewer prompts; there is no command for the end-of-study secret scan; a Stage A summary rejected only for lateness would be accepted when replayed in Stage B; a run that ends degraded with no document scores 0 and counts in the average; the identity probe also covers the 9 sweep models; `score` calls the two judges and checks each judge pair on the 40 paraphrases before its first rating; the 12 synthetic cases are 4 small, 4 medium, 4 large; units run one at a time; real mode never ran.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 2f84f29fafb7873e43b9ef0fa8d17af32c28e5f2
Diff against the start snapshot: /tmp/review-issue1402/T24-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402 (src/superclaude/cli/review/handoff/eval/cli.py, probes.py, stagep.py, runner.py, src/superclaude/cli/review/handoff_cmd.py, tests/review/test_review_handoff_eval_stages.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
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
