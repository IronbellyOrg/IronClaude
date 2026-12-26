6ada31a4348b539d8fc9d99587c0e337deac66fe
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/TASK-WF-plan02SafeSettin-20261225-151201.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 2: One numbered, private backup for the two package writers

Depends on: Task 1

In `src/superclaude/cli/install_hooks.py`, delete `_backup_path` (`:535-538`) and put in its place one private function, whose name does not contain `_backup_path` (nor does any other new name in `src/` or `tests/`; B1), that makes a private copy of a settings file at a given backup path: it creates the backup with `touch(mode=0o600, exist_ok=False)`, then runs `shutil.copy2`, and when the copy raises anything it deletes the file it created (and only that file) and raises the error again. It deletes nothing when the `touch` itself fails, so a name that is already taken, also by a dangling link, is left as it is.

- Hook step (`_merge_settings`, `:342-352`): the name comes from `_backup_target` of `src/superclaude/cli/install_keep.py:32`, and the private copy is made inside the existing `try`, so every failure is reported with today's message `Could not back up existing settings.json to <path>: <error>`, no backup path is returned and the settings file is not written. The copy still happens before the content is read (`:354`), so a malformed file is backed up privately too.
- User setup (`_write_settings`, `src/superclaude/cli/install_user_setup.py:160-169`): same name rule and same private copy; the import at `:37` no longer names `_backup_path`. An `OSError` from `_write_settings` is turned into a result by each of its three callers in that caller's own convention: `install_rules` (`:196`) and `apply_settings_defaults` (`:276`) return `False` with a message that names the settings file and the error; `configure_playwright_browser` (`:634`), which reports every problem as a warning and never fails the install, returns its warning form with the same facts.
- Rules step (`install_rules`, `:196-202`): it keeps the backup path that `_write_settings` returns and adds a `💾 Backup: <path>` line to its message, in the form `configure_playwright_browser` uses at `:636`.
- `tests/cli/test_install_hooks.py`: the import at `:34` and `test_backup_path_format` (`:533-539`) are changed to import `_backup_target` from `superclaude.cli.install_keep`; the test gets the name `test_settings_backup_name_format` and the same two assertions.
- The `datetime` import of `install_hooks.py` (`:27`) is removed if nothing else in the file uses it.

Dependents that must keep working: `backup_if_differs` (`install_keep.py:50`) and its five installer callers, unchanged; the backup assertions at `tests/cli/test_install_hooks.py:454` and `:497`, `tests/cli/test_install_user_setup.py:108`, `:236` and `:349`, and `tests/cli/test_update_command.py:338`; `test_case_6_permission_denied` (`tests/cli/test_install_hooks.py:465`), which keeps passing but does not reach the backup: its read-only folder makes creating the hooks folder fail first (`install_hooks.py:195-198`), with a message that contains "could not" (M4).

Acceptance criteria:
- These tests in `tests/cli/test_settings_write_safety.py` pass: `test_two_writes_in_one_second_keep_both_backups`, `test_three_writes_in_one_second_number_the_backups`, the hook-step and defaults-step cases of `test_occupied_backup_name_is_reported` (M8), `test_playwright_step_warns_when_the_settings_backup_fails` (M8), `test_rules_step_prints_its_settings_backup`, and the hook-step and defaults-step cases of `test_backup_is_private_during_the_copy` and `test_failed_backup_copy_leaves_no_partial_backup`.
- `grep -rnI "_backup_path" src/ tests/` prints nothing. This is the source's check 3 with `-I` added, which skips compiled files: the source's command also reports stale compiled files under `__pycache__` (B1).
- `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py tests/cli/test_update_command.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230

AC ids:
T2.AC1 = These tests in `tests/cli/test_settings_write_safety.py` pass: `test_two_writes_in_one_second_keep_both_backups`, `test_three_writes_in_one_second_number_the_backups`, the hook-step and defaults-step cases of `test_occupied_backup_name_is_reported` (M8), `test_playwright_step_warns_when_the_settings_backup_fails` (M8), `test_rules_step_prints_its_settings_backup`, and the hook-step and defaults-step cases of `test_backup_is_private_during_the_copy` and `test_failed_backup_copy_leaves_no_partial_backup`.
T2.AC2 = `grep -rnI "_backup_path" src/ tests/` prints nothing. This is the source's check 3 with `-I` added, which skips compiled files: the source's command also reports stale compiled files under `__pycache__` (B1).
T2.AC3 = `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py tests/cli/test_update_command.py -q` passes.
T2.AC4 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230
Global constraints: - Delivery files: `src/superclaude/cli/install_hooks.py`, `src/superclaude/cli/install_user_setup.py`, `src/superclaude/skills/ccsession-tag/retention.py`, `src/superclaude/cli/install_keep.py` (module comment only), `docs/getting-started/upgrading.md`, `tests/cli/test_install_hooks.py`, new `tests/cli/test_settings_write_safety.py`, and `CHANGELOG.md`. `tests/unit/test_cli_install.py` and `src/superclaude/cli/main.py` are not edited.
- Line numbers in this plan were read at head 445f042ad. The source's own numbers are from commit 62c0bbaaf.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. `superclaude install`, `update` and `doctor` are never run by hand on this machine (M3). Every test and every by-hand run uses a temporary home and passes explicit paths inside it.
- No test uses the network, Docker or the real `claude` program.
- The file-writing helpers are not merged or moved (issue 1773 owns that). `_atomic_write_json` stays in `src/superclaude/cli/install_hooks.py`; `src/superclaude/cli/init_lite.py` and `src/superclaude/cli/recommend/cache.py`, which hold their own copies, are not touched.
- Files shared with other open work, none in the same lines (table in `./artifacts/codegraph-grounding.md`): issue 1775 may edit `src/superclaude/cli/install_hooks.py` at `:104` and `:599-600` and the script-list tests of `tests/cli/test_install_hooks.py`; issue 1773 lists `install_hooks.py:516` as one copy it will merge later. This plan edits `install_hooks.py` at its imports, `:281-297`, `:340-364` and `:516-538`, and `tests/cli/test_install_hooks.py` at `:34` and `:533-539`. A task that finds it must edit `:104` or `:599-600` stops and asks the coordinator first.
- This work goes before deliverables 3 (pinned default plugin and browser install), 10 (remove unused code) and 11 (one copy loop) of issue 1766 and never runs alongside them, because they share files (M2).
- Left out on purpose, as the source says: a lock between two installers, refusing a linked hook script, deleting old settings backups, and `ccsession-tag/install.sh`.
- After `src/superclaude/skills/ccsession-tag/retention.py` changes, run `make sync-dev`; nothing under `.claude/` is staged.
- While building, run only the affected test files. The full test run happens once, before the commit, and belongs to the executor's regression gate, not to a task. In that gate the safety tests of deliverable 1 (`tests/cli/test_install_skill_safety.py`) are run again, because this work edits a shared file writer.
- Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged with the change.
- For whoever commits this work: take in `origin/integration` before each commit and never while a task is open. The Task 8 changelog entry is committed last.
- For whoever opens the pull request: paste the failing lines of `./artifacts/t1-failing.log`, the passing run `./artifacts/t6-passing.log` and the by-hand result `./artifacts/t6-by-hand.log`; state the two deliberate effects (a missing `settings.json` stays at mode 600 after the hook step; a linked `settings.json` is no longer replaced by a plain file, and a link to a read-only place now fails with a message); state that the `retention.py` fix reaches an existing installation only with `superclaude update` or `superclaude install --force`; name the shared files above and the deliverable 1 safety tests that were run again; and say that these places still state the general rule "hook scripts get no copy" and were not edited (M5): `README.md:68`; `docs/reference/troubleshooting.md:163`; `docs/user-guide/flags.md:358`; `docs/user-guide/how-we-work.md:3`; `docs/getting-started/installation.md:746`; `docs/developer-guide/technical-architecture.md:114`; `docs/onboarding/ironclaude-onboarding.html:510`; `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:368, 1282, 1335, 1624, 1667, 1883, 1884, 1887, 1890`; `src/superclaude/core/HOW-WE-WORK.md:3`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:3`.
Start sha: 6ada31a4348b539d8fc9d99587c0e337deac66fe
Diff against the start snapshot: Run `git diff <start sha> -- src tests` from the repository root to read the increment (three tracked files): src/superclaude/cli/install_hooks.py (the `datetime` import replaced by `from .install_keep import _backup_target`; `_merge_settings` takes its backup name from `_backup_target` and copies through the new `_private_copy`; the old name maker is deleted and `_private_copy` stands in its place), src/superclaude/cli/install_user_setup.py (imports; `_write_settings`; the three callers `install_rules`, `apply_settings_defaults` and `configure_playwright_browser` turn an `OSError` into their own result; `install_rules` adds the `Backup:` line) and tests/cli/test_install_hooks.py (the import and the renamed test `test_settings_backup_name_format`). The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t2-tests.log (the saved output of the three checks of the acceptance criteria, run after the change: the safety test file with its per-test result lines, the four test files of acceptance criterion 3, and the name search)
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/pytest-t2.args (the pytest arguments file that run used; it lists the four test files of acceptance criterion 3)
The tests in tests/cli/test_settings_write_safety.py that this task does not name (the retention cases, the mode and link tests, the two not-UTF-8 tests and the three hook-script tests) belong to Tasks 3 to 6 and still fail by design.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it, and prints only the change when the task did. tests/cli/test_settings_write_safety.py is such an untracked file; Read it from disk for its current text.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T15:23:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: `_backup_target` (src/superclaude/cli/install_keep.py:32) and `backup_if_differs` (src/superclaude/cli/install_keep.py:42) are unchanged; `_write_settings` has three callers, all in src/superclaude/cli/install_user_setup.py and all in the diff; `_merge_settings` has one caller, `install_hooks` in src/superclaude/cli/install_hooks.py, unchanged; `install_rules`, `apply_settings_defaults` and `configure_playwright_browser` are called by `install_user_setup` in the same file, which already combines (ok, message) results and is unchanged.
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
