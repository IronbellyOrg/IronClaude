2321e3e30bb2e2fd55f4b11b6d23cf971d185c35
Review one task for spec compliance.

Task brief: Task 13 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 13: Add /sc:release to the routing guide, its plugin copy and the two routing tests", plan lines 196-205; read them). Work asked: edit `src/superclaude/core/HOW-WE-WORK.md`: add one row for `/sc:release` in the "Other commands" table, directly after the `/sc:release-prep` row (that prep row already carries the one order sentence; leave it and add no second order sentence); the new row says `/sc:release` takes a tested staging commit through the release pull request, your hand merge, the tag and the GitHub release, runs after `/sc:release-prep` and release testing, is not `/sc:release-split` (a planning-only command), and is for a person, never a worker; it may backtick `/sc:release-prep` and `/sc:post-release` and names release testing in plain words (`/sc:release-testing` has no command file on this branch). Add one row in the lifecycle table of section 3.13 ("Specialist deliverables and operations") next to the "Tagged-release follow-through" row, saying `/sc:release` tags and publishes a release (that table is outside the two scanned blocks). Record the placement in `./artifacts/build-notes.md`. Copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. Add `sc:release` to `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py` and `release` to `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py`.
AC ids in bullet order:
T13.AC1: `sha256sum` of the source and the plugin copy are equal.
T13.AC2: `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py` passes.
T13.AC3: The new Other commands row says `/sc:release` is not `/sc:release-split`, the section 3.13 lifecycle table has a `/sc:release` row, and the guide holds the order sentence once (the `/sc:release-prep` row's, which names the four commands in order; no second copy is added).
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 2321e3e30bb2e2fd55f4b11b6d23cf971d185c35
Diff against the start snapshot: Tracked files changed: `src/superclaude/core/HOW-WE-WORK.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/core/test_how_we_work_routing_table.py`, `tests/recommend/test_routing_refresh.py`. Start snapshot tree 2321e3e30bb2e2fd55f4b11b6d23cf971d185c35 (the Task 12 state): `git diff 2321e3e30bb2e2fd55f4b11b6d23cf971d185c35 -- src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py`. The build note is in the untracked-then-staged package `artifacts/build-notes.md` (section "Routing guide placement (Task 13)"). You may run read-only commands and the tests (no edits, no git writes): `sha256sum` of the two copies, the two test files named in AC2, and every test file that reads HOW-WE-WORK (`grep -rl --include='test_*.py' HOW-WE-WORK tests`). Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
