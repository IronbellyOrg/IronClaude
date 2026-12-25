7ad8a1b99074f6c19e726300acd2601243cb5765
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/TASK-WF-plan02SafeSettin-20261225-151201.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 6: Save a linked hook script before it is updated, and report a dangling link

Depends on: Task 5

In the copy loop of `_copy_scripts` in `src/superclaude/cli/install_hooks.py` (`:281-297`), with `is_symlink()` tested before `exists()`:

- Destination is a dangling link, with or without `force`: nothing is written and the script goes to the failed list with a message that says it is a dangling link.
- Destination is a live link and `force` is not set: skipped, as today.
- Destination is a live link and `force` is set: inside the existing `try`, `backup_if_differs(src, dest_file)` from `src/superclaude/cli/install_keep.py:42` runs first. When it returns a path, that path is carried into the step's message next to the script's name. When it raises `OSError`, the existing `except` puts the script in the failed list and nothing is written. Then the copy and the `chmod` run as today, through the link.
- Destination is an ordinary file or missing: unchanged, overwritten with no copy.

In every case the loop goes on to the other scripts. `_copy_scripts` keeps its three return values; its only caller is `install_hooks` (`:200`).

Update the module comment of `src/superclaude/cli/install_keep.py` (`:8-9`): hook scripts are overwritten with no copy, except a hook script that is a link, whose differing file is saved first.

Then run the source's acceptance checks as restated in the acceptance criteria below (B1).

Acceptance criteria:
- `uv run pytest tests/cli/test_settings_write_safety.py tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py -q` passes in full (acceptance check 2 of the source), including `test_linked_hook_script_is_saved_then_updated`, `test_dangling_hook_script_link_is_reported_as_failed` and `test_linked_hook_script_whose_save_fails_is_not_written` (M1). The output is saved in `./artifacts/t6-passing.log`.
- `grep -rnI "_backup_path" src/ tests/` prints nothing (acceptance check 3, with `-I` as in Task 2; B1).
- By-hand check with the throwaway home of the source's "Acceptance checks" section (acceptance check 1): after `chmod 600` on the settings file under `$T`, the three steps `install_hooks`, `install_rules` and `apply_settings_defaults` run with `HOME="$T"` and explicit paths under `$T`; `stat -c %a` prints `600` and the earliest backup's content is `{"keep": 1}`. The commands and their output are saved in `./artifacts/t6-by-hand.log`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230

AC ids:
T6.AC1 = `uv run pytest tests/cli/test_settings_write_safety.py tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py -q` passes in full (acceptance check 2 of the source), including `test_linked_hook_script_is_saved_then_updated`, `test_dangling_hook_script_link_is_reported_as_failed` and `test_linked_hook_script_whose_save_fails_is_not_written` (M1). The output is saved in `./artifacts/t6-passing.log`.
T6.AC2 = `grep -rnI "_backup_path" src/ tests/` prints nothing (acceptance check 3, with `-I` as in Task 2; B1).
T6.AC3 = By-hand check with the throwaway home of the source's "Acceptance checks" section (acceptance check 1): after `chmod 600` on the settings file under `$T`, the three steps `install_hooks`, `install_rules` and `apply_settings_defaults` run with `HOME="$T"` and explicit paths under `$T`; `stat -c %a` prints `600` and the earliest backup's content is `{"keep": 1}`. The commands and their output are saved in `./artifacts/t6-by-hand.log`.
T6.AC4 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230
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
Start sha: 7ad8a1b99074f6c19e726300acd2601243cb5765
Diff against the start snapshot: Run `git diff <start sha> -- src tests` from the repository root to read the increment (two tracked files): src/superclaude/cli/install_hooks.py (the import of `backup_if_differs`, and the copy loop of `_copy_scripts`) and src/superclaude/cli/install_keep.py (the module comment only). The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t6-passing.log (the full saved output of acceptance check 2, after the change)
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/pytest-t6.args (the pytest arguments file that run used; it lists the four test files of acceptance check 2)
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t6-name-search.log (the saved output of the name search of acceptance check 3)
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t6-by-hand.log (the commands and output of the by-hand check on a throwaway home) and .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t6_by_hand.sh (the script that produced it; do not run it yourself, the saved log is the evidence)
This session's guard refuses a shell command whose text holds the name of the hook installer module, so run its tests with `uv run pytest @<path of pytest-t6.args>` and read it with the Read and Grep tools.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it, and prints only the change when the task did. tests/cli/test_settings_write_safety.py is such an untracked file; Read it from disk for its current text.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T15:23:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: `_copy_scripts` has one caller, `install_hooks` in the same file (unchanged; it prints each entry of the copied list and of the failed list as it is). `backup_if_differs` (src/superclaude/cli/install_keep.py) is unchanged and keeps its five installer callers.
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
