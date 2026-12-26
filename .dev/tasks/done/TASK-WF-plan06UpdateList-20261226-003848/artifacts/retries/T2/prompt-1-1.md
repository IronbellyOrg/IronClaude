f729d97ec391932d461b232d7b9555f1f79d5d03
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/TASK-WF-plan06UpdateList-20261226-003848.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 2: Run every step of update and install-skill through the step wrapper

Depends on: Task 1

In `src/superclaude/cli/main.py`:

- In `update` (`:367-472`), each of the eight direct calls goes through `_run_step`, with the same arguments as today: `install_core_files(force=True)` (`:394`), `install_commands(target_path=target_path, force=True)` (`:401`), `install_agents(force=True)` (`:407`), `install_all_skills(force=True)` (`:413`), `wire_ccsession()` (`:417`), `install_hooks(force=True)` (`:423`), `install_templates(force=True)` (`:428`) and `install_user_setup(force=True)` (`:433`). The order of the steps, the lines printed before each step, the retire step (`:436-448`), the read-only notice (`:450-458`) and the exit rule (`:460-472`) stay as they are.
- In `install_skill` (`:487-511`), the call at `:503-505` goes through `_run_step`, with the same arguments. `_run_step` already puts the mark `❌` in front of its message and the failure line at `:510` adds one too: the failure line prints the mark once: it adds `❌` only when the message does not already start with it, so the failures `install_skill_command` returns itself keep the mark.

AC ids:
T2.AC1 = `uv run pytest tests/cli/test_update_command.py -q -k "not test_list_reads_commands_from_the_target_folder and not test_importing_the_command_line_leaves_the_import_path_alone"` passes, including `test_update_reports_a_failing_step_and_runs_the_rest`, `test_install_skill_reports_a_failing_copy`, `test_update_refreshes_hooks_after_other_components`, `test_update_propagates_hook_install_failure`, `test_update_propagates_user_setup_failure` and both cases of `test_install_and_update_wire_failure_exit_nonzero`.
T2.AC2 = `grep -c "_run_step(" src/superclaude/cli/main.py` prints 18 (9 before this task): the definition line (`:18`), the eight calls of `install` (`:189-249`), eight in `update` and one in `install_skill`; `grep -n "= install_core_files(\|= install_commands(\|= install_agents(\|= install_all_skills(\|= wire_ccsession(\|= install_hooks(\|= install_templates(\|= install_user_setup(\|= install_skill_command(" src/superclaude/cli/main.py` prints nothing.
T2.AC3 = An error that is not an `OSError` still leaves `update` as an exception: `_run_step` is unchanged, and `uv run pytest tests/cli/test_install_failures.py -q` passes, including `test_run_step_reports_os_errors_but_not_programming_errors` (`:155-167`).
T2.AC4 = A successful `install-skill` prints the same two lines as before this task (`git diff` shows no change to `:501` and `:507-508` apart from the wrapper call between them).
T2.AC5 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:367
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
Start sha: f729d97ec391932d461b232d7b9555f1f79d5d03
Diff against the start snapshot: Run `git diff f729d97ec391932d461b232d7b9555f1f79d5d03 -- src` from the repository root to read the increment (one tracked file): src/superclaude/cli/main.py (in `update`, eight installer calls now go through `_run_step`; in `install_skill`, the call to `install_skill_command` goes through `_run_step` and the failure line gets its mark only once). Read the file from disk for its current text. The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t2-tests.log (the saved output of the two test runs the acceptance criteria name; each run starts with its command line and ends with an `rc=` line)
- .dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t2-checks.log (the saved output of the `_run_step(` count, the direct-call search, the diff and the lint and format checks)
The tests were written in Task 1 (tests/cli/test_update_command.py, unchanged in this task). You may run read-only commands (`git diff`, `git status`, `grep`), but do not run the tests in a way that writes into the checkout, never run `superclaude install`, `update`, `install-skill` or `doctor`, and never run anything against the real home folder.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it. Files this task added are untracked and are not in that diff; Read them from disk.

Codegraph context
index_state: fresh
checked_at: 2026-12-26T00:47:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-26T00:47:19Z; rows about src/superclaude/cli/main.py are leads because this run changed that file, so the list below was confirmed by Grep and Read. `update` and `install_skill` are command-line commands with no caller in product code. Their dependents are tests, none of them edited in this task: tests/cli/test_update_command.py (the `update` tests, `test_update_reports_a_failing_step_and_runs_the_rest` and `test_install_skill_reports_a_failing_copy`), tests/cli/test_install_failures.py (it exercises `_run_step` through `install`), and tests/unit/test_cli_install.py (not run in this task). `_run_step` itself (src/superclaude/cli/main.py:18-24) is unchanged.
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
