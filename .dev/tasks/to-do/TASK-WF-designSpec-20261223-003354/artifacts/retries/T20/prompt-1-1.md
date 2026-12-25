089079460127316938e24c9eea57346d701247d7
Review one task for spec compliance.

Task brief: Task 20 "Add the combination builder and its past-run data" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 20:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T20.AC1 (the pytest file passes: the output has at least 15 distinct-model arms, each with a provenance line, every model in U and none of class opus, sonnet or fable; with fewer than 15 citable rows the builder aborts with a message that names the shortfall and no arm is labelled `derived`; the id map is applied; every dropped panel has a recorded reason; an arm with a model outside `models` is marked `stage_p: false`), T20.AC2 (the task result states how many of the 15 arms are citable past rows today; if fewer than 15 the task records the shortfall in `./artifacts/t20-combos.md`, stops with the abort path working, does not invent rows, and asks the owner for the OD-14 answer), T20.AC3 (`git diff --stat` shows no change to `review-tiers.default.json`). The task body is part of the task. The task result file is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t20-combos.md. The owner answered OD-14 (extend the inventory search first; ask only if fewer than 15 past panels are citable; derived arms stay off) and OD-15 (qwen4-max appears in no arm). The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (8.4) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (7.4). The past-run report the data copies from is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/eval-workspaces/tasklist-review-panel/20261111-a1/COMBO-REPORT.md: check every data row's line number, label and model set against it, and check which rows the report says are not citable. Known and reported by the implementer, judge them yourself: P01, P04, P06 and P10 of MR 7.4 are not citable and P16 to P19 were added from later tables of the same report; P03 and P08 cite their `-src` rows; repeat-model arm X4 is kept with a note although its source row lacked the source document; `build_arms` returns the whole arms.json content and writes no file; "derived" means a row that was run but cannot be cited; the two controls have a short description instead of a report line.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 089079460127316938e24c9eea57346d701247d7
Diff against the start snapshot: /tmp/review-issue1402/T20-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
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

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/`, `tests/` and `.dev/eval-workspaces/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
