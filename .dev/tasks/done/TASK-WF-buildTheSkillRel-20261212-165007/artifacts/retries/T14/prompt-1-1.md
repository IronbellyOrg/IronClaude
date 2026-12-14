94968296eb0bb5272f57a3428fdda2883867b992
Review one task for spec compliance.

Task brief: Task 14 of the plan `.dev/tasks/to-do/TASK-WF-buildTheSkillRel-20261212-165007/TASK-WF-buildTheSkillRel-20261212-165007.md` (section "## Task 14: Add the user guide section, the changelog entry and sync the dev copies", plan lines 207-218; read them). Work asked: in `docs/user-guide/commands.md` add a row to the command table (beside the closeout and `/sc:release-prep` rows) and a section `/sc:release` modelled on the closeout and release-prep sections (usage, the `--check` flag, the hand-merge hand-off, the result block); update the command count line (line 11) if it counts commands. Add an entry under `## [Unreleased]` of `CHANGELOG.md` for the new command, next to the entries that pull requests 1351 and 1353 added (do not edit theirs). Run `make sync-dev` then `make verify-sync`; do not stage the resulting `.claude/` files. Then run the related suites and both lints once: `uv run pytest tests/skills tests/commands tests/core tests/recommend tests/docs -q`, `make lint` and `make lint-architecture`. Any failure that also fails on a clean `origin/integration` is listed with its name in `./artifacts/known-failures.md` (the clean copy is made with `git archive origin/integration | tar -x -C "$(mktemp -d)"`, no worktree). The builder updated the count line to 40 commands (38 on master plus `/sc:release-prep` and `/sc:release`) and the list of commands added after the v6.1.0 tag to six; judge that against `ls src/superclaude/commands`.
AC ids in bullet order:
T14.AC1: `make verify-sync` exits 0 and `git status` shows no staged path under `.claude/`.
T14.AC2: `docs/user-guide/commands.md` lists `/sc:release X.Y.Z [--check]` and the command count line (line 11) is updated if it counts commands.
T14.AC3: The changelog entry sits under `## [Unreleased]` and names `/sc:release`.
T14.AC4: The suites and both lints pass, or fail only in tests and checks that also fail on a clean `origin/integration`; any such failure is listed with its name in `./artifacts/known-failures.md`.
T14.AC5: No file the Task 12 audit reads (`SKILL.md`, `release.sh`, `release.md`) was edited after Task 12; if one was, Task 12's audit rows are redone and `uv run pytest tests/skills/test_worker_contract.py` passes again.
Global constraints: The plan's `## Constraints` section (plan lines 17-29 of the plan path above; read it). Quote from it for any constraint breach.
Start sha: 94968296eb0bb5272f57a3428fdda2883867b992
Diff against the start snapshot: Tracked files changed: `docs/user-guide/commands.md`, `CHANGELOG.md`. Start snapshot tree 94968296eb0bb5272f57a3428fdda2883867b992 (the Task 13 state): `git diff 94968296eb0bb5272f57a3428fdda2883867b992 -- docs/user-guide/commands.md CHANGELOG.md`. Untracked and unchanged since Task 12: `src/superclaude/skills/sc-release-protocol/SKILL.md`, `scripts/release.sh`, `src/superclaude/commands/release.md`: compare each with the Task 12 start tree `8a2c863ff9a08debabf7adb5f6733503b399e77d` (for example `git show 8a2c863ff9a08debabf7adb5f6733503b399e77d:src/superclaude/commands/release.md | diff - src/superclaude/commands/release.md`; SKILL.md and release.sh are expected to be unchanged since the Task 12 build, which is itself after that start tree, so the check is that `uv run pytest tests/skills/test_worker_contract.py -q` passes). The known-failures note is `artifacts/known-failures.md` in the package. You may run read-only commands and tests (no edits, no git writes): `make verify-sync`, `uv run pytest tests/skills/test_worker_contract.py tests/docs -q`, `git diff --cached --name-only | grep '^.claude'`; the clean `origin/integration` copy is in the folder named in `/tmp/.clean-integ-path-1269` (run the one failing test there with `cd "$(cat /tmp/.clean-integ-path-1269)" && uv run --project . pytest tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified -q`). The full related suites take about 9 minutes; the builder's result was 6916 passed, 4 skipped, 2 xfailed, 1 failed (the test above) and both lints exit 0; rerun only what you need. Worktree root: /home/coder/workspaces/worktrees/IronClaude/release-skill. Codegraph context: index_state=fresh checked_at=2026-12-14T19:48:09Z; graph rows are leads only.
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
