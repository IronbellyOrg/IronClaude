b231d0c8aee7b26f5940f679a2ea1b0df160212e
Review one task for spec compliance.

Task brief: ## Task 3: Write the driver verbs intake, read, derive, texts, preview and resume

Rewrite `scripts/iterclick.py` as one driver with the verbs `intake`, `read`, `derive`, `texts`, `preview` and `resume`, the state file recording which steps ended, one `ITERCLICK <verb> <ok|wait|stop>` line per verb, a small dict of stop sentences, the result block, an atomic write that refuses a text holding the token, and the preview files `preview.md` and `preview.json` with the plan code. `intake` makes the run folder `<state_root>/<run id>/`.

Depends on: Task 1, Task 2

Acceptance criteria:
- `intake` through `preview` run on the fake ClickUp and fake GitHub with reads only and end at a wait that names the approval lines; `--resume <run id>` prints the steps that ended and the next verb.
- With no `--previous` and no earlier run, intake stops with a sentence that tells the person to pass `--previous <dir>` or `none`.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1

Global constraints: - Scripts use the standard library only; run Python with `uv run`. Edit under `src/superclaude/`, then `make sync-dev`; never stage `.claude/` copies.
- The ClickUp token is only read from `CLICKUP_API_TOKEN` and never printed or written. Nothing is ever deleted in ClickUp and logged time is never touched.
- Tests: one per script behaviour that stays; no broken-copy tests and no test per error code (the owner ruled them out). Every id, name and url in a committed file is made up.
- Do not use `docs/designs/sc-iteration-clickup.md` or `.dev/brainstorms/20261210-iteration-clickup-skill/` as guidance; both are deleted by Task 8.
Start sha: b231d0c8aee7b26f5940f679a2ea1b0df160212e
Diff against the start snapshot: The repository is the current working directory (an absolute path is given at the end). The start snapshot is the git tree b231d0c8aee7b26f5940f679a2ea1b0df160212e. Run `git diff b231d0c8aee7b26f5940f679a2ea1b0df160212e -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py src/superclaude/skills/sc-iteration-clickup-protocol/templates/preview.md src/superclaude/skills/sc-iteration-clickup-protocol/templates/result.md` for changed and deleted files, and Read in full every file under those paths that is new (`git status --short -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py src/superclaude/skills/sc-iteration-clickup-protocol/templates/preview.md src/superclaude/skills/sc-iteration-clickup-protocol/templates/result.md` lists them). Read-only commands only. Files that other tasks of the plan own are not part of this task's diff.
Delta diff from the previous reviewed tree (empty on the first review): (judge the whole diff above)
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:1162 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:57 "every stop prints one" chk=amiss:n,false:y,harm:n,constraint:n family=stop-block fix=in `main`, call `ctx.block(...)` on every `Stop`, not only when `ctx.run_id` is set
F2.1 family=stop-block: the catch-all (ValueError, OSError) stop did not print the result block (fixed). F2.2 family=preview-lines: the preview wait must print the exact approval lines (fixed)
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
