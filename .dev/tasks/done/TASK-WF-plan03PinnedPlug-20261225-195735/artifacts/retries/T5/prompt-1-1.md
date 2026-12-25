38bda2b10d33ecf43e4488787007bc7e3911db5b
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/TASK-WF-plan03PinnedPlug-20261225-195735.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 5: Download the browser with one fixed Playwright version

Depends on: Task 4

In `src/superclaude/cli/install_user_setup.py`:

- Add one named constant for the Playwright version, `1.66.1`, beside the other Playwright constants (`:62-74`), with a one-line comment that says it is the version of the `playwright` package the browser download runs.
- In `_install_chromium` (`:583-608`), the command at `:594` names the package as `playwright@` followed by that constant. Nothing else of the command, its environment or its working folder changes.

In `tests/cli/test_install_user_setup.py`, the expected command at `:1215` becomes the pinned form, built from the module's constant.

AC ids:
T5.AC1 = `uv run pytest tests/cli/test_install_user_setup.py -q -k "playwright"` passes, including `test_playwright_installer_is_version_pinned` and `test_playwright_browser_installs_chromium_when_none`.
T5.AC2 = `grep -n '"playwright"' src/superclaude/cli/install_user_setup.py` prints nothing: the bare package name is no longer an argument of a command.
T5.AC3 = The only caller, `configure_playwright_browser` (`src/superclaude/cli/install_user_setup.py:611-660`), is unchanged.
T5.AC4 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:249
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
Start sha: 38bda2b10d33ecf43e4488787007bc7e3911db5b
Diff against the start snapshot: Run `git diff 38bda2b10d33ecf43e4488787007bc7e3911db5b -- src tests` from the repository root to read the increment (two tracked files): src/superclaude/cli/install_user_setup.py (the new constant `_PLAYWRIGHT_VERSION` with its one-line comment after `_PW_PATH`, and the command list in `_install_chromium`, now spread over several lines with `f"playwright@{_PLAYWRIGHT_VERSION}"`) and tests/cli/test_install_user_setup.py (the expected command in `test_playwright_browser_installs_chromium_when_none`, built from `setup._PLAYWRIGHT_VERSION`). The test `test_playwright_installer_is_version_pinned` was added by Task 2 and is unchanged here. The plan's line numbers for these files were read before Tasks 2 to 4 added lines, so the places are now further down. The task also added this untracked evidence file, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/artifacts/t5-tests.log (the saved output of the pytest run of acceptance criterion 1 with one result line per test, then the grep of acceptance criterion 2 with its exit code)
You may run read-only commands (`git diff`, `git status`, `grep`); never run anything against the real home folder.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it. Files this task added are untracked and are not in that diff; Read them from disk.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T20:12:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: `_install_chromium` has one caller in the package, `configure_playwright_browser` in the same file (unchanged; confirm with the diff), which `install_user_setup` calls; `superclaude install` reaches that at src/superclaude/cli/main.py:249. `_PLAYWRIGHT_VERSION` is new and is read only by `_install_chromium` and by the two tests named above. Tests that replace `_install_chromium` with a fake (the other `test_playwright_browser_*` tests) are unchanged and are in the saved run.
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
