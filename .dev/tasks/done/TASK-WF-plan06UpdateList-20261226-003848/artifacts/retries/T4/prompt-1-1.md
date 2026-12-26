683021dbb398a0456e597d8013e8461a4de5e26e
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/TASK-WF-plan06UpdateList-20261226-003848.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
In `src/superclaude/cli/doctor.py`:

- In `_check_skills_installed` (`:331-380`), the loop at `:352-354` reads each command file on its own. A file whose read raises `OSError` (no permission, broken link) or `ValueError` (not UTF-8; `UnicodeDecodeError` is a `ValueError`) is remembered by its path and the loop goes on to the next file. When at least one file could not be read, the check returns `passed` as `False` and its details hold the line `Could not read command file(s): ` followed by the paths, sorted and joined with `, `. The same line is also returned under a `warnings` key, added only when a file could not be read, so `superclaude doctor` prints it without `--verbose` (`src/superclaude/cli/main.py:540-548`) and the other results keep their exact shape. When command-required skills are also missing, the existing line `Missing command-required skill(s): ...` (`:366`) is in the details as well. With every file readable, the three existing results (`:362-380`) are returned as today.
- In `_check_codegraph` (`:146-224`), the `except` at `:210` also catches `ValueError`, as the one at `:195` already does.
- `skill_activation_targets` in `src/superclaude/cli/install_skills.py` is not changed.

AC ids:
T4.AC1 = `uv run pytest tests/unit/test_cli_doctor.py -q` passes in full, including both cases of `test_skill_check_names_an_unreadable_command_file` and `test_codegraph_check_survives_a_claude_md_that_is_not_utf8`, and the four existing skills-check tests at `:35-87` unchanged.
T4.AC2 = The dependents keep working: `run_doctor` (`src/superclaude/cli/doctor.py:38`, `:47`) is unchanged, and `uv run pytest tests/cli/test_update_command.py -q -k "doctor or codegraph"` passes (`:524-534` calls `_check_codegraph`).
T4.AC3 = `git diff -- src/superclaude/cli/install_skills.py` prints nothing.
T4.AC4 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:520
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
Start sha: 683021dbb398a0456e597d8013e8461a4de5e26e
Diff against the start snapshot: Run `git diff 683021dbb398a0456e597d8013e8461a4de5e26e -- src` from the repository root to read the increment (one tracked file): src/superclaude/cli/doctor.py (`_check_skills_installed` reads each command file on its own and names the ones it could not read; the `except` after the CLAUDE.md read in `_check_codegraph` also catches `ValueError`). Read the file from disk for its current text. The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t4-tests.log (the saved output of the two test runs the acceptance criteria name; each run starts with its command line and ends with an `rc=` line)
- .dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t4-checks.log (the saved diff of this task, the empty diff of the files that must stay unchanged, among them src/superclaude/cli/install_skills.py, and the lint and format checks; its `sys.path` search belongs to Task 5 and is not part of this task)
The tests were written in Task 1 (tests/unit/test_cli_doctor.py, unchanged in this task). You may run read-only commands (`git diff`, `git status`, `grep`), but do not run the tests in a way that writes into the checkout, never run `superclaude install`, `update`, `install-skill` or `doctor`, and never run anything against the real home folder.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it. Files this task added are untracked and are not in that diff; Read them from disk.

Codegraph context
index_state: fresh
checked_at: 2026-12-26T00:47:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-26T00:47:19Z; rows about files this run changed are leads, so the list below was confirmed by Grep over `src` and `tests` and Read. Dependents of `_check_skills_installed` and `_check_codegraph` outside the touched set: tests/unit/test_cli_doctor.py (lines 40, 54, 61, 79, 261-323, 382, 401), tests/cli/test_update_command.py:524-534 (`_check_codegraph`), and the display loop of the `doctor` command in src/superclaude/cli/main.py (it calls `run_doctor` at line 542 and prints each check's `warnings` without `--verbose`), also reached by tests/cli/test_install_retired_mcp.py:597. Inside the touched file: `run_doctor` calls them at src/superclaude/cli/doctor.py:38 and :47, both unchanged.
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
