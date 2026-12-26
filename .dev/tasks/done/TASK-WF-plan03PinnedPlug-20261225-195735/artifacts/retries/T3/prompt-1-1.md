91dc4ff7c8264d8380421f68190b1db5e0f5783f
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/TASK-WF-plan03PinnedPlug-20261225-195735.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 3: Move the plugin into the pinned catalogue and carry an opt-out over

Depends on: Task 2

In `src/superclaude/cli/user_settings_defaults.json`:

- Replace the key `understand-anything@understand-anything` (`:41`) by `understand-anything@ironclaude` with the value `true`, at the same place in `enabledPlugins`.
- Remove the `understand-anything` entry from `extraKnownMarketplaces` (`:52-57`), so that `claude-plugins-official` is the only entry left.
- Add a third entry to the `plugins` list of `ironclaudeMarketplace` (after TypeSafe, `:76-85`): name `understand-anything`, description `Understand-Anything v2.10.6, pinned by IronClaude`, and a `source` object with these keys in this order: `source` = `git-subdir`, `url` = `https://github.com/Lum1104/Understand-Anything.git`, `path` = `understand-anything-plugin`, `ref` = `v2.10.6`, `sha` = `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370`.
- Line `:9` (`skipDangerousModePermissionPrompt`) and every other line stay as they are.

In `src/superclaude/cli/install_user_setup.py`, add one pair to `_RENAMED_PLUGINS` (`:51`): `understand-anything@ironclaude` maps to `understand-anything@understand-anything`. The code that uses the map (`:266-272`) is not changed.

In `tests/cli/test_install_user_setup.py`, update what this change makes untrue:

- `:693`: the assertion that the marketplace `Lum1104/Understand-Anything` is added becomes an assertion that no recorded command holds `Lum1104`.
- `:697`: the expected install id becomes `understand-anything@ironclaude`, and the test also asserts that this install comes after the one catalogue add, as it already does for Ponytail and TypeSafe (`:704-712`).
- `:157`: the comment on field order says that the monitor of the Coder project reads `repo`, `ref`, `sha` in turn for the `github` entries, and that the `git-subdir` entry of Understand-Anything has `url` and `path` instead of `repo`.
- `:304-323`, in `test_settings_defaults_carry_old_ponytail_opt_out`: the test also sets `off["enabledPlugins"]["understand-anything@ironclaude"] = False` beside the TypeSafe line (`:310`), and the comment at `:307` says that every catalogue plugin is switched off.

AC ids:
T3.AC1 = `grep -n -A8 '"understand-anything"' src/superclaude/cli/user_settings_defaults.json` shows one entry, and its `sha` line holds the 40-character commit `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370` (acceptance check 1 of the source; the second half of that check, the `git ls-remote` line, is in `./artifacts/t1-plugin-review.md`).
T3.AC2 = `grep -c "Lum1104" src/superclaude/cli/user_settings_defaults.json` prints 1, and `git diff -- src/superclaude/cli/user_settings_defaults.json` shows no change to the line of `skipDangerousModePermissionPrompt`.
T3.AC3 = `uv run pytest tests/cli/test_install_user_setup.py -q -k "(defaults or opt_out or pin or plugins or skill_creator) and not playwright"` passes, including `test_defaults_ship_understand_anything_pinned`, `test_understand_anything_opt_out_survives_the_move`, `test_plugins_move_understand_anything_to_its_pin`, `test_plugins_install_missing_enabled_defaults` and the Ponytail and TypeSafe tests at `:122-176` and `:282-323`; `test_both_copies_on_prints_how_to_remove_the_unpinned_one` may still fail until Task 4.
T3.AC4 = The dependents keep working: `apply_settings_defaults` (`src/superclaude/cli/install_user_setup.py:243-307`) and `install_plugins` (`:425-558`) are unchanged in this task apart from the one map entry.
T3.AC5 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:249
Global constraints: - Delivery files: `src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/cli/install_user_setup.py`, `src/superclaude/cli/issue_watch/launch.py` (one docstring only), `docs/getting-started/installation.md`, `tests/cli/test_install_user_setup.py`, `tests/issue_watch/test_find_orca_parity.py` and `CHANGELOG.md`. `tests/unit/test_cli_install.py` and `src/superclaude/cli/main.py` are not edited.
- Line numbers in this plan were read at head 12af8d09e. The source's own numbers are from commit 62c0bbaaf. The table of places is in `./artifacts/codegraph-grounding.md`.
- Decided by the coordinator on 2026-12-25, after the source's "Check before building" found that the plugin sits in the subfolder `understand-anything-plugin` of its repository: the catalogue entry uses the source form `git-subdir` with the fields in the order `source`, `url`, `path`, `ref`, `sha`, and `url` is the full address `https://github.com/Lum1104/Understand-Anything.git`, not the short owner and repository form. This replaces the source's `repo`, `ref`, `sha` wording wherever the source names the fields. A task that finds the short form is required stops and asks the coordinator before changing it.
- The pinned values are tag `v2.10.6` and commit `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370` for the plugin, and version `1.66.1` for Playwright, both read on 2026-12-25. A newer upstream release found while building is noted for the pull request and is not taken.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. `superclaude install`, `update` and `doctor` are never run by hand on this machine. Every test and every by-hand run uses a temporary home and passes it explicitly. Each pytest command a task of this plan names, and the Task 6 by-hand command, is started as `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest ...` (`python ...` by hand), so the temporary home and the unset folder overrides hold before the code is loaded; the criteria below leave this prefix out. The executor's full run before the commit is not changed by this.
- No test uses the network, Docker or the real `claude` program. The only network reads in this plan are the read-only upstream reads of Task 1, which run nothing they download.
- `skipDangerousModePermissionPrompt` (`src/superclaude/cli/user_settings_defaults.json:9`) is left as it is: the owner's answer on it is pending and deliverable 8 of issue 1766 handles it.
- An old plugin key that is `true` in a user's settings is never removed or changed. No command is ever run against `understand-anything@understand-anything` or the `understand-anything` marketplace.
- Left out on purpose, as the source says: pinning other unpinned packages such as `@playwright/mcp@latest` in `src/superclaude/cli/install_mcp.py`. Also left as it is: the by-hand hint `npx playwright install chromium` in the warning at `src/superclaude/cli/install_user_setup.py:648-649`, which the source does not name.
- The upstream monitor that a test comment names is kept in another project (`scripts/staging_parity.py:57-58` names `.github/workflows/ironclaude-upstream-monitor.yml` of the Coder project). That project is not touched.
- Files shared with other open work: issue 1779 (pull request 1900) changes `src/superclaude/skills/ccsession-tag/retention.py`, `install.sh` and `tests/unit/test_install_ccsession.py`; issue 1775 (pull request 1899) and issue 1853 touch the installer and `src/superclaude/hooks/scripts`. This plan edits none of those files. A task that finds it must edit one of them stops and asks the coordinator first.
- This work goes before deliverables 8 (dangerous-mode prompt default) and 11 (one copy loop) of issue 1766 and never runs alongside them, because they share files.
- While building, run only the affected test files. The full test run happens once, before the commit, and belongs to the executor's regression gate, not to a task. In that gate the safety tests of deliverables 1 and 2 (`tests/cli/test_install_skill_safety.py`, `tests/cli/test_settings_write_safety.py`) are run again, because this work edits `src/superclaude/cli/install_user_setup.py`.
- Evidence a task owns goes under `./artifacts/` in this package. `.dev/tasks/` is staged with the change, except a generated record of more than 1,000 lines, which is left out of the tracked set and listed with its sha256 in a `raw-records.md` beside it.
- For whoever commits this work: take in `origin/integration` before the commit and never while a task is open. The Task 8 changelog entry is written last.
- For whoever opens the pull request: paste the failing lines of `./artifacts/t2-failing.log`, the passing run `./artifacts/t6-passing.log` and the by-hand result `./artifacts/t6-by-hand.log`; give the tag, the commit and the review paragraph of `./artifacts/t1-plugin-review.md`; name the changed test file `tests/issue_watch/test_find_orca_parity.py` and the one difference it still pins; and under a heading for what is not verified, say (a) that acceptance check 4 of the source (a fresh install on a throwaway workspace) was not run on this machine, so that Claude Code honours `ref` and `sha` on a `git-subdir` entry rests on its documentation until then, and (b) that the upstream monitor of the Coder project reads `repo`, `ref`, `sha` and may miss an entry that has `url` instead of `repo`. Under the same heading, also say that the by-hand result covers the settings merge only and is not check 4, and that sub-issue 1801 is not ready to close until check 4 has passed on a throwaway workspace other than this machine, with a build that contains this change, and its result is posted on the sub-issue. Name the sub-issue only with a `Refs` line. Ask the coordinator who runs check 4. Also say there that whoever runs check 4 records the `gitCommitSha` held for `understand-anything@ironclaude` in that workspace's `~/.claude/plugins/installed_plugins.json`, runs `superclaude install` a second time and records the plugin step's whole message; anything other than the pinned commit and "already installed" is reported on the sub-issue before it is closed. Say that `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (in several sections, including its open question C3) and `docs/designs/issue-watcher.md` (lines 106 and 640) still say the installer's Orca check raises on some odd replies, that this work does not change them, and that it makes the change question C3 asks about. Name `tests/cli/test_install_skill_safety.py` and `tests/cli/test_settings_write_safety.py` as the earlier safety tests that were run again.
Start sha: 91dc4ff7c8264d8380421f68190b1db5e0f5783f
Diff against the start snapshot: Run `git diff 91dc4ff7c8264d8380421f68190b1db5e0f5783f -- src tests` from the repository root to read the increment (three tracked files): src/superclaude/cli/user_settings_defaults.json (the plugin key renamed in `enabledPlugins`, the `understand-anything` marketplace entry removed, a third catalogue entry added), src/superclaude/cli/install_user_setup.py (one pair added to `_RENAMED_PLUGINS`; the dict now spans four lines, so every later line number of that file is three higher than the plan's) and tests/cli/test_install_user_setup.py (the four updates the task names; the plan's line numbers for this file are those before Task 2 added its tests, so the places are now further down: search for `Lum1104`, `install_ua`, `Key order matters` and `every` near `typesafe@ironclaude`). The task also added this untracked evidence file, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/artifacts/t3-tests.log (the saved output of the checks of acceptance criteria 1 to 3, run after the change: the two grep commands, the diff of the defaults file, and the pytest run with one result line per test; failure tracebacks are filtered out of the log to keep it short)
`test_both_copies_on_prints_how_to_remove_the_unpinned_one` still fails in that log; the task's third acceptance criterion allows this until Task 4. You may run read-only commands (`git diff`, `git status`, `grep`); never run anything against the real home folder.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it. Files this task added are untracked and are not in that diff; Read them from disk.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T20:12:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: `_RENAMED_PLUGINS` is read in one place, `apply_settings_defaults` (src/superclaude/cli/install_user_setup.py:271-274), unchanged. The defaults file is read by `apply_settings_defaults` (:248) and `install_plugins` (:441-443), both unchanged; `install_plugins` builds its `pinned` map from the catalogue entries' `source.sha` (:460-464), unchanged. tests/unit/test_cli_install.py:92 only names the defaults file in a list of shipped files and is not edited. docs/getting-started/installation.md:649 and :653 still name the old id and the removed marketplace; Task 7 of the plan changes those lines, not this task.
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
