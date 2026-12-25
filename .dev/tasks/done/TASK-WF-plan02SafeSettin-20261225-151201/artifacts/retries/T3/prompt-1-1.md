30a11cf9272277c943790d858887f8f14b2abd16
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/TASK-WF-plan02SafeSettin-20261225-151201.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 3: The same backup rules in the retention script

Depends on: Task 1

In `write_settings` of `src/superclaude/skills/ccsession-tag/retention.py` (`:160-177`), replace the unchecked copy at `:165-166` with the script's own short version of the same rules; the script runs on its own and imports nothing from the package. The name is `settings.json.bak.<stamp>`, and while that name exists `-2`, `-3` and so on are added, as `_backup_target` does. The backup is created with mode 600 and "only if new" before `shutil.copy2` runs. When the copy raises, the file this call created is deleted and the error is raised again, before any temporary file is made, so the settings file is not written. A name held by a dangling link fails at the create: the error is reported and nothing is deleted (M8). `main` already reports an `OSError` (`:252-258`). The rest of the function is unchanged. Then run `make sync-dev`.

Dependents that must keep working: `ensure` (`retention.py:233`), the start of the script by `src/superclaude/cli/install_ccsession.py:108-121`, and the retention tests of `tests/unit/test_ccsession_tag.py:5381-5419` (one backup with the original bytes after a change, none when nothing changed).

Acceptance criteria:
- `test_retention_script_does_not_overwrite_a_backup` and the retention cases of `test_occupied_backup_name_is_reported` (M8), `test_backup_is_private_during_the_copy` and `test_failed_backup_copy_leaves_no_partial_backup` in `tests/cli/test_settings_write_safety.py` pass.
- `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_install_ccsession.py -q` passes (a failure in `tests/unit/test_ccsession_tag.py` that depends on this session's settings is rerun with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset before it counts).
- `make verify-sync` passes, and `git status --short` lists no path under `.claude/` as staged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:222

AC ids:
T3.AC1 = `test_retention_script_does_not_overwrite_a_backup` and the retention cases of `test_occupied_backup_name_is_reported` (M8), `test_backup_is_private_during_the_copy` and `test_failed_backup_copy_leaves_no_partial_backup` in `tests/cli/test_settings_write_safety.py` pass.
T3.AC2 = `uv run pytest tests/unit/test_ccsession_tag.py tests/unit/test_install_ccsession.py -q` passes (a failure in `tests/unit/test_ccsession_tag.py` that depends on this session's settings is rerun with the CCSESSION, ANTHROPIC and CLAUDE environment variables unset before it counts).
T3.AC3 = `make verify-sync` passes, and `git status --short` lists no path under `.claude/` as staged.
T3.AC4 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:222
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
Start sha: 30a11cf9272277c943790d858887f8f14b2abd16
Diff against the start snapshot: Run `git diff <start sha> -- src tests` from the repository root to read the increment (one tracked file): src/superclaude/skills/ccsession-tag/retention.py (`write_settings`: the unchecked copy is replaced by the numbered name, the private create and the cleanup; the module docstring's `ensure` paragraph says so). `make sync-dev` was then run; its copies under `.claude/` are ignored by git and so are in no diff (compare `.claude/skills/ccsession-tag/retention.py` with the source file to check the copy). The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t3-tests.log (the saved output, after the change, of: the retention cases of the safety test file, the two test files of acceptance criterion 2, `make verify-sync`, and the count of staged paths under `.claude/`)
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/pytest-t3.args (the pytest arguments file that run used; it lists the two test files of acceptance criterion 2)
- .dev/tasks/to-do/TASK-WF-plan02SafeSettin-20261225-151201/artifacts/t3-sync.log (the output of `make sync-dev`)
The second run in t3-tests.log takes about five minutes; you may rely on the saved line or rerun it with `uv run pytest @<path of pytest-t3.args>`. This session's guard refuses a shell command whose text holds the word ccsession or the name of the hook installer module, so pass such paths through an arguments file or use the Read and Grep tools.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it, and prints only the change when the task did. tests/cli/test_settings_write_safety.py is such an untracked file; Read it from disk for its current text.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T15:23:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: `write_settings` has one caller, `ensure` (src/superclaude/skills/ccsession-tag/retention.py), unchanged, whose `OSError` is reported by `main` in the same file; the script is started by src/superclaude/cli/install_ccsession.py (unchanged), and tests/unit/test_ccsession_tag.py holds its existing tests (unchanged).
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
