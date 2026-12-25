2346241667525c547410ea8d18db553ec2d58200
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/TASK-WF-plan02SafeSettin-20261225-151201.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 4: Keep the mode, keep the link, and write through a private temporary file

Depends on: Task 2

Rewrite the body of `_atomic_write_json` in `src/superclaude/cli/install_hooks.py` (`:516-532`), following what `write_settings` of the retention script already does (`retention.py:160-177`); the function keeps its name, its place and its two arguments. In this order:

- Resolve the path with `os.path.realpath`, so a link stays a link and the file it points to is written.
- Create the resolved file's parent folder when it is missing.
- Remember the resolved file's permission bits when it exists; a file that does not exist gets mode 600.
- Create the temporary file with `tempfile.mkstemp` in the resolved file's folder, with the prefix `.<resolved file name>.tmp.` (for a settings file that is `.settings.json.tmp.`, the name `tests/cli/test_install_hooks.py:524` searches for).
- Write the content, then apply the remembered mode with `os.chmod`, then swap with `os.replace`.
- On any failure the original is unchanged and the temporary file is removed, as today.

The folder creation at `install_hooks.py:332` and at `install_user_setup.py:162` stays; it creates the link's own folder. No caller changes.

Stated effects, which also go in the pull request: a missing `settings.json` is created with mode 600 and stays 600 after the hook step; a linked `settings.json` is no longer replaced by a plain file, and when the link points to a read-only place the step fails with its existing message (`Atomic write to <path> failed`); the marketplace file written by `_write_catalog` (`install_user_setup.py:388`) goes through the same function, so a new one is created with mode 600 and an existing one keeps its mode. A file that an earlier install widened is not repaired.

Dependents that must keep working: `_merge_settings` (`:486`), `_write_settings` (`install_user_setup.py:168`), `_write_catalog` (`:388`), and `test_case_8_atomic_write_no_partial` (`tests/cli/test_install_hooks.py:507`), which replaces `os.replace` as seen by the module and expects the original unchanged and no leftover.

Acceptance criteria:
- These tests in `tests/cli/test_settings_write_safety.py` pass: every case of `test_rewrite_keeps_the_file_mode`, `test_new_settings_file_is_private`, `test_temporary_file_is_never_more_readable`, `test_linked_settings_file_stays_a_link` and `test_settings_link_with_a_missing_target_folder`.
- `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_update_command.py tests/cli/test_install_skill_safety.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230

AC ids:
T4.AC1 = These tests in `tests/cli/test_settings_write_safety.py` pass: every case of `test_rewrite_keeps_the_file_mode`, `test_new_settings_file_is_private`, `test_temporary_file_is_never_more_readable`, `test_linked_settings_file_stays_a_link` and `test_settings_link_with_a_missing_target_folder`.
T4.AC2 = `uv run pytest tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_update_command.py tests/cli/test_install_skill_safety.py -q` passes.
T4.AC3 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:230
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
Start sha: 2346241667525c547410ea8d18db553ec2d58200
Diff against the start snapshot: Run `git diff <start sha> -- src tests` from the repository root to read the increment (one tracked file): src/superclaude/cli/install_hooks.py (two new imports, `stat` and `tempfile`, and the rewritten body of `_atomic_write_json`). The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t4-tests.log (the saved output, after the change, of the safety test file with its per-test result lines and of the four test files of acceptance criterion 2; the long run time on its line 37 was machine load, the same file runs in about two seconds)
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/pytest-t4.args (the pytest arguments file that run used; it lists the four test files of acceptance criterion 2)
The six tests in tests/cli/test_settings_write_safety.py that still fail (the two not-UTF-8 tests and the hook-script tests) belong to Tasks 5 and 6 by design. This session's guard refuses a shell command whose text holds the name of the hook installer module, so run its tests with `uv run pytest @<path of pytest-t4.args>` and read it with the Read and Grep tools.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it, and prints only the change when the task did. tests/cli/test_settings_write_safety.py is such an untracked file; Read it from disk for its current text.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T15:23:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: `_atomic_write_json` has three callers, none in the diff and none needing a change: `_merge_settings` (src/superclaude/cli/install_hooks.py:489), `_write_settings` (src/superclaude/cli/install_user_setup.py:172) and `_write_catalog` (src/superclaude/cli/install_user_setup.py:407); `test_case_8_atomic_write_no_partial` (tests/cli/test_install_hooks.py:507) calls it directly. src/superclaude/cli/init_lite.py and src/superclaude/cli/recommend/cache.py only name it in comments and hold their own copies, which the plan leaves alone.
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
