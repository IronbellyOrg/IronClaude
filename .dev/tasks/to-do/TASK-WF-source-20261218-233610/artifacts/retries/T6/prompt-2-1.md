b231d0c8aee7b26f5940f679a2ea1b0df160212e
Review one task for spec compliance.

Task brief: ## Task 6: Replace the test helpers and write the unit tests

Under `tests/skills/iteration_clickup/` keep `fake_clickup.py` and `planrun.py` (trimmed to what the tests use, with create, update and comment routes and a lost-reply switch on the fake) and the fixtures the tests read; write `test_clickup_api.py`, `test_gh_read.py`, `test_config.py`, `test_plan.py`, `test_rollover.py` and `test_items.py`, one test per behaviour that stays. Delete every other file in that folder.

Depends on: Task 2

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup -q` passes the unit files.
- No test builds a broken copy of a file or tests one error code each.

Global constraints: - Scripts use the standard library only; run Python with `uv run`. Edit under `src/superclaude/`, then `make sync-dev`; never stage `.claude/` copies.
- The ClickUp token is only read from `CLICKUP_API_TOKEN` and never printed or written. Nothing is ever deleted in ClickUp and logged time is never touched.
- Tests: one per script behaviour that stays; no broken-copy tests and no test per error code (the owner ruled them out). Every id, name and url in a committed file is made up.
- Do not use `docs/designs/sc-iteration-clickup.md` or `.dev/brainstorms/20261210-iteration-clickup-skill/` as guidance; both are deleted by Task 8.
Start sha: b231d0c8aee7b26f5940f679a2ea1b0df160212e
Diff against the start snapshot: The repository is the current working directory (an absolute path is given at the end). The start snapshot is the git tree b231d0c8aee7b26f5940f679a2ea1b0df160212e. Run `git diff b231d0c8aee7b26f5940f679a2ea1b0df160212e -- tests/skills/iteration_clickup/fake_clickup.py tests/skills/iteration_clickup/planrun.py tests/skills/iteration_clickup/world.py tests/skills/iteration_clickup/kit.py tests/skills/iteration_clickup/loader.py tests/skills/iteration_clickup/conftest.py tests/skills/iteration_clickup/test_clickup_api.py tests/skills/iteration_clickup/test_config.py tests/skills/iteration_clickup/test_gh_read.py tests/skills/iteration_clickup/test_plan.py tests/skills/iteration_clickup/test_rollover.py tests/skills/iteration_clickup/test_items.py tests/skills/iteration_clickup/guard.py tests/skills/iteration_clickup/fixtures` for changed and deleted files (a deleted file shows as deleted), and Read in full every file under those paths that is new (untracked: `git status --short -- tests/skills/iteration_clickup/fake_clickup.py tests/skills/iteration_clickup/planrun.py tests/skills/iteration_clickup/world.py tests/skills/iteration_clickup/kit.py tests/skills/iteration_clickup/loader.py tests/skills/iteration_clickup/conftest.py tests/skills/iteration_clickup/test_clickup_api.py tests/skills/iteration_clickup/test_config.py tests/skills/iteration_clickup/test_gh_read.py tests/skills/iteration_clickup/test_plan.py tests/skills/iteration_clickup/test_rollover.py tests/skills/iteration_clickup/test_items.py tests/skills/iteration_clickup/guard.py tests/skills/iteration_clickup/fixtures` lists them). Read-only commands only; never edit, stage or run a write. Files that other tasks of the plan own are not part of this task's diff.
Delta diff from the previous reviewed tree (empty on the first review): (the fix pass changed only the files named by the earlier findings; judge the whole diff above)
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T6.AC2 at=tests/skills/iteration_clickup/test_plan.py:33-49 anchor="No test builds a broken copy of a file" chk=amiss:y,false:n,harm:n,constraint:n family=broken-copy fix=delete the two tests that break a built run
F1.2 ac=T6.AC2 at=tests/skills/iteration_clickup/test_preview_iteration4.py:183-188 anchor="No test builds a broken copy of a file" chk=amiss:y,false:n,harm:n,constraint:n family=broken-copy fix=drop the half that alters a copy of the template
F1.3 ac=T6.AC2 at=tests/skills/iteration_clickup/test_config.py:22-37 anchor="no test per error code" chk=amiss:y,false:n,harm:n,constraint:n family=broken-copy fix=replace the five-case parametrized test
F2.2 ac=scope at=tests/skills/iteration_clickup/fixtures/recorded anchor="and the fixtures the tests read" chk=amiss:n,false:n,harm:n,constraint:y family=extra-files fix=delete the recorded fixtures no test reads
F2.3 ac=scope at=tests/skills/iteration_clickup/fake_clickup.py:90 anchor="trimmed to what the tests use" chk=amiss:n,false:n,harm:n,constraint:y family=fake-not-trimmed fix=trim fake_clickup.py to what the kept tests use and keep the lost-reply switch on the stateful fake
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
