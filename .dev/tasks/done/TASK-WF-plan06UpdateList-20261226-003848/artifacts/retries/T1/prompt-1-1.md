69029fa1bc78f0b116d5a6725efb568d901ee9b0
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/TASK-WF-plan06UpdateList-20261226-003848.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 1: Add the new tests and record that they fail on today's code

Add six tests (the five of the source's "Failing-first tests" table and one for `install-skill`, which the source's "What changes" names beside `update`), make the listing stubs accept an argument, run the new tests once against the unchanged code and save the output. Every test uses a home under pytest's `tmp_path` (in `tests/cli/test_update_command.py` the autouse fixture `isolated_home_guard` at `:35-61` already sets it) and uses no network and no real program.

In `tests/cli/test_update_command.py`:

- `_stub_listings` (`:155-168`): the replacement at `:168` accepts any arguments and still returns an empty list, so that a listing function called with a folder works with the stub.
- `test_update_reports_a_failing_step_and_runs_the_rest`: the installers are replaced as `_stub_installers` (`:76-98`) does, and then `superclaude.cli.install_core.install_core_files` is replaced by a function named `install_core_files` that records its call and raises `PermissionError`. `CliRunner().invoke(main, ["update"])` gives exit code 1; the output holds the word "failed" and the text `install_core_files`; `result.exception` is a `SystemExit` and not a `PermissionError`; and the recorded calls hold, in this order after the core step, `install_commands`, `install_agents`, `install_all_skills`, `wire_ccsession`, `install_hooks`, `install_templates`, `install_user_setup`.
- `test_install_skill_reports_a_failing_copy`: `superclaude.cli.install_skill.install_skill_command` is replaced by a function that raises `PermissionError`. `CliRunner().invoke(main, ["install-skill", "confidence-check", "--target", <a folder under tmp_path>])` gives exit code 1; the output holds "failed"; `result.exception` is a `SystemExit`; and the failure line holds the mark `❌` once, not twice. Before the replacement, a first call that installs `no-such-skill` with the same `--target` gives exit code 1 and its output holds `❌` exactly once (this call passes today and is a guard).
- `test_list_reads_commands_from_the_target_folder`: a folder under `tmp_path` holds one file `example.md`; the home holds no command file; the installers are stubbed with `_stub_installers` the listings are not stubbed, and `PATH` is set to an empty folder under `tmp_path` (as `test_install_list_prints_codegraph_block_read_only` does at `:494-496`) so that no real `codegraph` runs. `CliRunner().invoke(main, ["install", "--list", "--target", <that folder>])` gives exit code 0, its output holds a `Commands:` line that ends with `1 installed`, and no installer was called. A second call whose `--target` names a folder that does not exist gives exit code 0 and a `Commands:` line that ends with `0 installed` (this second half already passes today and is a guard).
- `test_importing_the_command_line_leaves_the_import_path_alone`: a new Python process started with `sys.executable` and `-c` copies `sys.path`, imports `superclaude.cli.main`, and prints whether `sys.path` equals the copy; the test asserts exit code 0 and the printed answer `True`.

In `tests/unit/test_cli_doctor.py`:

- `test_skill_check_names_an_unreadable_command_file`, parametrized over two cases: two files `bad.md` and `worse.md` in the commands folder whose bytes are not UTF-8 (`b"\xff\xfe\x00"`), and two files of the same names that are symbolic links to a path that does not exist. Each case calls `_check_skills_installed(skills_dir=..., commands_dir=...)` three times, adding to the same folders: first with only the two unreadable files and no skill; then after installing the skill `sc-other` with `_write_skill` (`:26-32`); then after adding the command `recommend` with `_write_command` (`:18-24`), which needs the skill `sc-recommend`, which is not installed. Every call returns without raising, has `passed` `False`, has in `details` the line `Could not read command file(s): ` followed by both full paths, sorted and joined with `, `, and has `warnings` equal to a list holding only that line; the details of the third call also hold `Missing command-required skill(s): sc-recommend`, which shows that the other files are still checked.
- `test_codegraph_check_survives_a_claude_md_that_is_not_utf8`: with the `cg_home` fixture (`:229-238`), `.claude/CLAUDE.md` under that home holds the bytes `b"\xff\xfe\x00"`; `_check_codegraph(home=cg_home.home)` returns a result with the name `codegraph MCP registration` and does not raise.

AC ids:
T1.AC1 = The two test files hold the six tests named above; no test reads or writes outside `tmp_path` and none uses the network.
T1.AC2 = `./artifacts/t1-failing.log` holds the output of one `uv run pytest tests/cli/test_update_command.py tests/unit/test_cli_doctor.py -q` run restricted to the six new tests, on the code before Tasks 2 to 5. It shows these failing: `test_update_reports_a_failing_step_and_runs_the_rest`, `test_install_skill_reports_a_failing_copy`, `test_list_reads_commands_from_the_target_folder`, `test_importing_the_command_line_leaves_the_import_path_alone`, both cases of `test_skill_check_names_an_unreadable_command_file`, and `test_codegraph_check_survives_a_claude_md_that_is_not_utf8`. A test of this list that passes on the unchanged code is reported in the task's notes with the reason, and is not changed to force a failure.
T1.AC3 = `uv run pytest tests/cli/test_update_command.py -q -k "list_does_not_wire"` still passes: the changed stub keeps `test_install_list_does_not_wire` (`:171-176`) working.
T1.AC4 = No line of the two files outside the six new tests and the one stub line is changed in this task.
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
Start sha: 69029fa1bc78f0b116d5a6725efb568d901ee9b0
Diff against the start snapshot: Run `git diff 69029fa1bc78f0b116d5a6725efb568d901ee9b0 -- tests` from the repository root to read the increment (two tracked files): tests/cli/test_update_command.py (the one stub line in `_stub_listings` and four new tests appended at the end) and tests/unit/test_cli_doctor.py (two new tests appended at the end, one of them parametrized over two cases). Read the files from disk for their current text. The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t1-failing.log (the saved output of the one run of the six new tests on the code before Tasks 2 to 5; its first line is the command)
- .dev/tasks/to-do/TASK-WF-plan06UpdateList-20261226-003848/artifacts/t1-guard.log (the saved output of the `list_does_not_wire` run)
The six tests fail by design in this task: Tasks 2 to 5 change the product code that makes them pass. You may run read-only commands (`git diff`, `git status`), but do not run the tests in a way that writes into the checkout, and never run anything against the real home folder.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it. Files this task added are untracked and are not in that diff; Read them from disk.

Codegraph context
index_state: fresh
checked_at: 2026-12-26T00:47:19Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: none: this task changes no product symbol. The new tests call `main` of src/superclaude/cli/main.py and `_check_skills_installed` and `_check_codegraph` of src/superclaude/cli/doctor.py, all unchanged in this task, and the existing test helpers `_stub_installers`, `_write_command`, `_write_skill` and the fixtures `isolated_home_guard` and `cg_home`, all unchanged. The changed helper `_stub_listings` is used by `test_install_list_does_not_wire`, `test_install_list_prints_codegraph_block_read_only` and `test_one_patched_codegraph_ready_is_seen_by_install_list_install_and_doctor` in the same file.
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
