1169006b4658138a32e0e401c5e1cebd8e162323
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/TASK-WF-plan02SafeSettin-20261225-151201.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 1: Write the settings safety tests and record that they fail on today's code

Create `tests/cli/test_settings_write_safety.py` with the sixteen tests of the source's "Failing-first tests" table and two more (M1, M8). Run it once against the unchanged code and save the output.

Rules for every test in the file:

- An automatic fixture sets `HOME` and `CLAUDE_CONFIG_DIR` to folders under pytest's `tmp_path` with `monkeypatch.setenv`, and the modules under test (`superclaude.cli.install_hooks`, `superclaude.cli.install_user_setup`, `superclaude.cli.install_keep`) are imported after that, inside the fixture or the test. Every call passes its path explicitly (`install_hooks(<tmp settings path>)`, `install_rules(<tmp home>)`, `apply_settings_defaults(<tmp home>)`).
- The hook step gets its own small stand-in for the shipped hooks, built the way the `fake_source_hooks` fixture of `tests/cli/test_install_hooks.py:45` does (a `hooks.json` and a scripts folder under `tmp_path`, with the four source locators of `superclaude.cli.install_hooks` replaced: `_get_hooks_source`, `_get_hooks_scripts_source`, `_get_legacy_scripts_source` and `_get_hooks_source_root`; M7).
- The retention script is loaded from `src/superclaude/skills/ccsession-tag/retention.py` with `importlib.util.spec_from_file_location`, as `tests/unit/test_session_keep.py:28` loads its script, and its `write_settings` is called on a path under `tmp_path`.
- "Clock frozen" means the time source is replaced in every module that builds a backup name: `datetime` as seen by `superclaude.cli.install_hooks` (today's `_backup_path`, replaced with `raising=False` so the test still runs after Task 2 removes the import) and by `superclaude.cli.install_keep`, and `time.gmtime` as seen by the loaded retention script.
- The file never contains the text `_backup_path` (acceptance check 3 of the source).

The tests, by name:

- `test_two_writes_in_one_second_keep_both_backups`: clock frozen; `install_hooks` and then `apply_settings_defaults` on one settings file leave two backups; the first holds the original bytes and the second name ends in `-2`.
- `test_three_writes_in_one_second_number_the_backups`: clock frozen; three writes leave three backups with no suffix, `-2` and `-3`, in that order.
- `test_retention_script_does_not_overwrite_a_backup`: clock frozen and that second's backup name already taken by a file; `write_settings` of the retention script writes a new `-2` file and leaves the existing one unchanged.
- `test_backup_is_private_during_the_copy`: parametrized over the hook step, the defaults step, the retention script, and the hook step with a malformed settings file; `shutil.copy2` as seen by the writer is wrapped (the wrapper acts only when the copy's source is the settings file and passes every other call to the real function; M6), and when it starts the backup file already exists with mode 600.
- `test_failed_backup_copy_leaves_no_partial_backup`: parametrized over the same three writers; the wrapped copy (limited to the settings file as above; M6) writes some bytes to the destination and raises `OSError`; no file named like a backup is left from this run, an earlier backup placed by the test is unchanged, the settings file's bytes are unchanged, and the result is a failure (a `False` result for the two package steps, an `OSError` from `write_settings` for the script).
- `test_occupied_backup_name_is_reported`: clock frozen and the backup name held by a dangling link; parametrized over the hook step, the defaults step and the retention script (M8); for the two package steps the result is `False` and its message names the settings file, and for the script `write_settings` raises `OSError` (M8); in every case the link is still a link, nothing exists at the link's target, and the settings file is unchanged.
- `test_rewrite_keeps_the_file_mode`: parametrized over modes 600, 640 and 644, each under umask 022 and 077 (the umask is set with `os.umask` and restored in a `finally`); after `install_hooks` the mode equals the mode before.
- `test_new_settings_file_is_private`: `install_hooks` on a missing settings file creates it with mode 600.
- `test_temporary_file_is_never_more_readable`: the original has mode 644; `os.chmod` and `os.replace` as seen by `superclaude.cli.install_hooks` are wrapped. At the `chmod` of the temporary file (a name that starts with `.settings.json.tmp.`) its mode is still 600 and its content is already complete JSON; at the swap its mode is 644. The test fails when no such `chmod` was seen.
- `test_linked_settings_file_stays_a_link`: `settings.json` is a link to a file in another folder under `tmp_path`; after `install_hooks` the link is still a link and the file behind it has the new content.
- `test_settings_link_with_a_missing_target_folder`: `settings.json` is a link to a file in a folder that does not exist; after `install_hooks` the folder and the file exist, the file has mode 600 and the link is still a link.
- `test_hook_merge_reports_a_file_that_is_not_utf8`: the settings file holds bytes that are not valid UTF-8; `install_hooks` returns `False` with "refusing to write" and the backup path in the message, and the settings file's bytes are unchanged.
- `test_user_setup_reports_a_file_that_is_not_utf8`: the same file; `apply_settings_defaults` and `install_rules` each return `False` with "left untouched", and the settings file's bytes are unchanged. The test asserts nothing about rule files.
- `test_rules_step_prints_its_settings_backup`: the output of `install_rules` on a home with an existing `settings.json` holds the path of the settings backup it made.
- `test_linked_hook_script_is_saved_then_updated`: a hook script in the hooks folder is a live link to a file whose content differs from the shipped one; after `install_hooks(..., force=True)` the link is still a link, the file behind it has the shipped content, the old content is in a saved copy next to the link, the saved path is in the message, and the result is success.
- `test_dangling_hook_script_link_is_reported_as_failed`: parametrized over `force` true and false; the result is `False`, the message names that script as failed, nothing exists at the link's target, and another script is installed.
- `test_linked_hook_script_whose_save_fails_is_not_written` (M1): `hooks/freshness-pre-edit.sh` is a live link to a file under `tmp_path` with mode 644 whose content differs from the shipped one; `shutil.copy2` as seen by `superclaude.cli.install_keep` is wrapped to record the call and raise `OSError("disk full")` when the source argument is the link path, and to pass every other call to the real function; then `install_hooks(<tmp settings path>, force=True)`. The wrapper raised exactly once; the linked file's bytes and mode 644 are unchanged; the link still points to the same path; the result is `False`; the message contains `freshness-pre-edit.sh: disk full`; `hooks/freshness-post-read.sh` is installed with the shipped content.
- `test_playwright_step_warns_when_the_settings_backup_fails` (M8): on Linux only; the settings file holds a browser path that no longer exists, `_newest_chromium` is replaced to return a file under `tmp_path` (nothing is installed, no network) and the backup copy raises `OSError`; the first value of `configure_playwright_browser`'s result is `True`, the message names the settings file and the error, and the settings file's bytes are unchanged.

Acceptance criteria:
- `tests/cli/test_settings_write_safety.py` exists and holds the eighteen (M1, M8) test functions named above; no test reads or writes outside `tmp_path`, and none uses the network.
- `./artifacts/t1-failing.log` holds the output of `uv run pytest tests/cli/test_settings_write_safety.py -q` on the code before Tasks 2 to 6 and shows failures for the failing-first cases; the cases of `test_rewrite_keeps_the_file_mode` that match today's umask result may pass.
- `grep -n "_backup_path" tests/cli/test_settings_write_safety.py` prints nothing, and `tests/unit/test_cli_install.py` is unchanged (`git diff --stat` does not list it).

AC ids:
T1.AC1 = `tests/cli/test_settings_write_safety.py` exists and holds the eighteen (M1, M8) test functions named above; no test reads or writes outside `tmp_path`, and none uses the network.
T1.AC2 = `./artifacts/t1-failing.log` holds the output of `uv run pytest tests/cli/test_settings_write_safety.py -q` on the code before Tasks 2 to 6 and shows failures for the failing-first cases; the cases of `test_rewrite_keeps_the_file_mode` that match today's umask result may pass.
T1.AC3 = `grep -n "_backup_path" tests/cli/test_settings_write_safety.py` prints nothing, and `tests/unit/test_cli_install.py` is unchanged (`git diff --stat` does not list it).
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
Start sha: 1169006b4658138a32e0e401c5e1cebd8e162323
Diff against the start snapshot: The task changed no tracked file. `git diff <start sha>` is empty for every tracked path, and `tests/unit/test_cli_install.py` is not listed by `git diff --stat`. The task added two untracked files, which are the whole increment; Read each in full from the repository root:
- tests/cli/test_settings_write_safety.py (new file, the eighteen test functions)
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t1-failing.log (new file, the saved pytest output on the unchanged code; cite it as ./artifacts/t1-failing.log:<line>)
The unchanged code under test is src/superclaude/cli/install_hooks.py, src/superclaude/cli/install_user_setup.py, src/superclaude/cli/install_keep.py and src/superclaude/skills/ccsession-tag/retention.py (read-only context).

Codegraph context
index_state: fresh
checked_at: 2026-12-25T15:23:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: none (the task changes no symbol; it only adds a test file).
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
