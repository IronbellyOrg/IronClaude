94c92dbade49eec2a3a81c7d2722a5cac6d1f931
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/TASK-WF-plan06UpdateList-20261226-003848.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
Add one entry under `## [Unreleased]` in `CHANGELOG.md`, above the entry at `:7` and in its style (a `###` heading that names issue 1766, part 06, then bullets). It states what a user will see:

- A step of `superclaude update` that fails on a file-system error (for example a read-only folder) is now reported as failed; the other steps still run and the command ends with exit code 1 instead of a traceback. `superclaude install-skill` reports such a failure the same way.
- `superclaude install --list --target <folder>` now counts the commands in that folder; a folder that does not exist shows none installed.
- `superclaude doctor` no longer crashes on a command file it cannot read (no permission, not UTF-8, broken link): the skills check fails and names the file. A `~/.claude/CLAUDE.md` that is not UTF-8 no longer crashes the codegraph check.
- Loading the command line no longer adds a folder to Python's import path.

AC ids:
T6.AC1 = `CHANGELOG.md` has one new entry under `## [Unreleased]` that names issue 1766, part 06, and states each point above; no other entry is changed.
T6.AC2 = The entry makes no claim beyond what Tasks 2 to 5 changed: it does not say that errors other than file-system errors are caught, that `update` or `doctor` were tried on a real installation, or that the listing of core files, agents, skills or templates follows `--target`.
Global constraints: - Delivery files: `src/superclaude/cli/main.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/doctor.py`, `tests/cli/test_update_command.py`, `tests/unit/test_cli_doctor.py` and `CHANGELOG.md`. `tests/unit/test_cli_install.py` and `tests/cli/test_install_failures.py` are not edited. `src/superclaude/cli/install_skills.py` is not edited: `skill_activation_targets` (`:36-38`) has a second caller.
- Lines `:130-160` of `src/superclaude/cli/install_commands.py` (`_get_commands_source`) belong to issue 1786 and are not touched. The plugin-copy fallback (issue 1786) and the merge of the file-writing helpers (issue 1773) are not part of this work.
- Line numbers in this plan were read at head 365f37e87. The source's own numbers are from commit 62c0bbaaf. The table of places is in `./artifacts/codegraph-grounding.md`.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. `superclaude install`, `update` and `doctor` are never run by hand on this machine; the only by-hand command of this plan is `superclaude --version` in Task 5. Every test uses a home under pytest's `tmp_path`. Each pytest command a task of this plan names, and the Task 5 by-hand command, is started as `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" ...`, so the temporary home and the unset folder overrides hold before the code is loaded; the criteria below leave this prefix out. The executor's full run before the first commit is not changed by this.
- No test uses the network, Docker or the real `claude` program.
- `_run_step` (`src/superclaude/cli/main.py:18-24`) is used as it is: it turns an `OSError` into a failed step and lets every other error through. Its body is not changed.
- Files shared with other open work, read on 2026-12-25: issue 1170 (open) and issue 1786 (open) are named by the source; no open pull request lists any delivery file of this plan. A task that finds another open change on the same lines stops and asks the coordinator first.
- This work goes before deliverable 11 (one copy loop) of issue 1766, which also edits `src/superclaude/cli/install_commands.py`, and never runs alongside it.
- While building, run only the affected test files. The full test run happens once, before the first commit, and belongs to the executor's regression gate, not to a task. This work edits no shared file writer and not the shared function that starts programs, so the safety tests of deliverables 1 to 3 need no extra run beyond that full run.
- Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged with the change, except a generated record of more than 1,000 lines, which is left out of the tracked set and listed with its sha256 in a `raw-records.md` beside it.
- For whoever commits this work: take in `origin/integration` before each commit and never while a task is open. The Task 6 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`; code taken in at that point is not retested by this plan.
- For whoever opens the pull request: paste the failing lines of `./artifacts/t1-failing.log`, the passing run `./artifacts/t5-passing.log` and the by-hand result `./artifacts/t5-version.log`; name the four audit statements the source lists as settled; link issue 1766 with one `Refs` line that says "part 06" and never with a closing keyword; and say what was not checked: `update`, `install --list` and `doctor` were not run by hand on any machine, and the "no permission" case of an unreadable command file is covered by the same code path as the two tested cases but has no test of its own.
Start sha: 94c92dbade49eec2a3a81c7d2722a5cac6d1f931
Diff against the start snapshot: Run `git diff 94c92dbade49eec2a3a81c7d2722a5cac6d1f931 -- CHANGELOG.md` from the repository root to read the increment (one tracked file): CHANGELOG.md (one new entry under `## [Unreleased]`, above the entry for part 03). Read the file from disk for its current text. To judge whether the entry claims more than Tasks 2 to 5 changed, read the product change with `git diff HEAD -- src` (src/superclaude/cli/main.py, src/superclaude/cli/install_commands.py, src/superclaude/cli/doctor.py). This task added no evidence file. You may run read-only commands (`git diff`, `git status`, `grep`), but do not run tests, never run `superclaude install`, `update`, `install-skill` or `doctor`, and never run anything against the real home folder.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it. Files this task added are untracked and are not in that diff; Read them from disk.

Codegraph context
index_state: fresh
checked_at: 2026-12-26T00:47:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: none: this task changes no code symbol. CHANGELOG.md is read by people; a Grep for tests that read its `[Unreleased]` section found none that pin this entry.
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
