74091ec8076015f9e75657fea806ac08a7d93fc8
Review one task for spec compliance.

Task brief: T2. Plan file (read "## Task 2" for the full text): /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-designSpec-20261224-022910/TASK-WF-designSpec-20261224-022910.md ; design: source.md in the same folder (sections 2, 4, 5); requirements R2, R9, R10, R12, R26, R32 in /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/brainstorms/20261224-jev-duplicate-check-trial/merged-requirements.md. Task: in `jev_trial.py` add `store_dir()`, `locked(store)`, `write_json(path, obj)`, record creation and reading, and the record states. Explicit instructions added by the coordinator for this build (2026-12-24, verbatim): "Close the three open medium gaps of REPORT.md (F3, F4, F5) while you build, each with a test: refuse token counts that are not whole numbers; name the report's coverage rules and totals; fill every record field, with 'unavailable' where a value is unknown. The readings and the counting rule stay easy to change in one place: the owner confirms them before the switch-on." (F3 belongs to Task 3, F4 to Task 4, F5 to Task 5.) T2.AC1: `store_dir()` returns `<main checkout>/.dev/issues/1728/jev-trial` from the main checkout and from a linked worktree of it, and `None` when the common git folder is not named `.git`; the folder gets a `.gitignore` holding `*`. T2.AC2: records are written with mode 0600 by temporary file and `os.replace`. T2.AC3: thirty processes creating records at once leave exactly 20; a fresh process sees the count; the same filing id is never recorded twice. T2.AC4: a held lock makes record creation give up within about 2 seconds; without `fcntl` the result is `skipped`. T2.AC5: a `started` record older than 600 seconds reads as `not_run` with reason `did_not_finish`, and no later write changes it; no write happens once `comparison.md` exists.
Global constraints: Change only these files: `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py` (new), `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/skills/sc-issue-protocol/refs/create.md` and `tests/skills/test_issue_jev_trial.py` (new). Existing tests are not edited; if one breaks, stop and ask. / `jev_trial.py` uses the standard library only and reuses, unchanged, `index_line`, `read_origin`, `kinds_found` and `parse` and `_cells`; it adds its own folder to `sys.path` to import them. / No command takes a repository, a key, an address or a limit as an argument. / No task makes a real call to Jev or any outside service, and none runs `superclaude install`. Tests use a fake server on 127.0.0.1, run in a temporary git repository, so no real trial folder is read or written, and never hold more issues than this repository has. / A key, a reply body or an exception message is never printed, stored or logged. / `src/superclaude/` is the source of truth; `.claude/` copies come from `make sync-dev` and are never staged.
Start sha: 74091ec8076015f9e75657fea806ac08a7d93fc8
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-designSpec-20261224-022910/artifacts/diffs/T2-r1-1.diff (all changes of this task outside .dev/). Parent-run check on this tree: `uv run pytest tests/skills/test_issue_jev_trial.py` gave 20 passed; ruff check and format check passed.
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
