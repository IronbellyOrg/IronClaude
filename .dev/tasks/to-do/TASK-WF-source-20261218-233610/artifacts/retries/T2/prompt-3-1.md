b231d0c8aee7b26f5940f679a2ea1b0df160212e
Review one task for spec compliance.

Task brief: ## Task 2: Write the plan reader, the rollover rules and the item builder

Create `scripts/lib/plan.py` (read `facts.json`, `config.lock.json`, `plan/map.json`, `keys.tsv` of a planning run into one projection with one refusal that names file and key; read previous stories from a handoff folder's `stories.json` or from the newest earlier run folder's `plan.json`; clean story titles). Trim `scripts/lib/rollover.py` to the outcome rules without rulings, the old item actions (`close`, `comment`, `leave`, already-correct), the previous person rule and the hand-made listing with ids `h-01` and on. Create `scripts/lib/items.py` (build wanted feature and task items from the plan and the live list, mark each `create` or `exists`, fill the two item templates, build the ClickUp create body, write and check the `texts.md` file, compute the due date in milliseconds from end date, local time and time zone). Delete `scripts/lib/inputs.py`, `texts.py`, `preview.py`, `state.py`, `journal.py` and `approvals.py` once nothing imports them.

Acceptance criteria:
- The projection of an Iteration 4 shaped plan has 5 features, 12 tasks and 129 stories; a story on two tasks, an unknown person or a missing file is refused by name.
- Every row of the outcome table of the source yields its word; unresolved stories leave their old item; a feature item closes only when all its tasks are closed or closing.
- Item names are `<prefix> <iteration>: <feature>` and `<person>: <iteration>, <feature> (<n> issue|issues)`; the text check fails an unfilled marker, a web address or a missing acceptance line.

Global constraints: - Scripts use the standard library only; run Python with `uv run`. Edit under `src/superclaude/`, then `make sync-dev`; never stage `.claude/` copies.
- The ClickUp token is only read from `CLICKUP_API_TOKEN` and never printed or written. Nothing is ever deleted in ClickUp and logged time is never touched.
- Tests: one per script behaviour that stays; no broken-copy tests and no test per error code (the owner ruled them out). Every id, name and url in a committed file is made up.
- Do not use `docs/designs/sc-iteration-clickup.md` or `.dev/brainstorms/20261210-iteration-clickup-skill/` as guidance; both are deleted by Task 8.
Start sha: b231d0c8aee7b26f5940f679a2ea1b0df160212e
Diff against the start snapshot: The repository is the current working directory (an absolute path is given at the end). The start snapshot is the git tree b231d0c8aee7b26f5940f679a2ea1b0df160212e. Run `git diff b231d0c8aee7b26f5940f679a2ea1b0df160212e -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/items.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py` for changed and deleted files, and Read in full every file under those paths that is new (`git status --short -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/plan.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/items.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py` lists them). Read-only commands only. Files that other tasks of the plan own are not part of this task's diff.
Delta diff from the previous reviewed tree (empty on the first review): (judge the whole diff above)
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py:158 anchor="the old item actions (`close`, `comment`, `leave`, already-correct)" chk=amiss:n,false:n,harm:n,constraint:y family=rollover-actions fix=add the `already-correct` word, returned when the live task is closed and already holds the marker comment, and pass the comment check into `item_action`
F2.1 ac=scope at=rollover.py item_action anchor="the old item actions" family=rollover-actions: a closed task with an unresolved story must be `leave`, not `comment` (fixed after round 2: the unresolved and no-story checks now run before the closed handling; a test covers it)
Saved-probe re-check hit locations (may be empty): (none)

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


Repository: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c2
Package: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c2/.dev/tasks/to-do/TASK-WF-source-20261218-233610
