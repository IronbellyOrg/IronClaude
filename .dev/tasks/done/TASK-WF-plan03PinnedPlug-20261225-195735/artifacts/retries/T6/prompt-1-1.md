3103ad59d287e9c1649380148a196a1742355dc2
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/TASK-WF-plan03PinnedPlug-20261225-195735.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 6: Treat odd Orca output as "not Orca" instead of crashing

Depends on: Task 5

In `_find_orca` of `src/superclaude/cli/install_user_setup.py` (`:310-333`):

- The walk over `topics` (`:331`) moves inside the existing `try` (`:320-330`).
- `TypeError` joins the errors the `except` catches.
- An entry of `topics` that is not an object is skipped; only an object whose `name` is `orca-cli` counts.
- A candidate whose reply cannot be used is skipped and the next candidate is tried, as other bad output already is.

`_find_orca` has a second implementation that is compared with it, `find_orca` in `src/superclaude/cli/issue_watch/launch.py`, and a test file that pins the comparison. Update both to the new behaviour:

- `tests/issue_watch/test_find_orca_parity.py`: the module docstring (`:1-19`), the table of malformed replies (`:70-84`) and the test at `:173-188` say today that the original raises on ten replies. After this task the original returns without raising on all ten. For nine of them (`topics` null, a number, a boolean, a text, an object, and a list whose entries are a number, a text, null or a list) both functions give no result, and the test asserts that for both. For the tenth, a list with a non-object entry before an `orca-cli` object, the original now accepts the candidate (it skips the non-object entry, as the source asks) while `find_orca` still rejects it: the test pins this as the one remaining difference and says why. The test at `:191-198` and every other test of the file keep their meaning.
- `src/superclaude/cli/issue_watch/launch.py:314-322`: the docstring of `_lists_orca_cli` no longer says the original raises; it names the one remaining difference instead. No code line of that file changes.

Then save this build's evidence (closing the sub-issue also needs acceptance check 4, see Constraints):

- the full passing run of the test file in `./artifacts/t6-passing.log`;
- a by-hand run in `./artifacts/t6-by-hand.log`: in a folder made with `mktemp -d`, a file `.claude/settings.json` in that folder that holds only `understand-anything@understand-anything` as `false` under `enabledPlugins`; one command, started as the Constraints section says with `HOME` set to that folder, calls `apply_settings_defaults` with that folder as the home; the log holds the command, the step's message and the `enabledPlugins` map afterwards. No other step is run, and nothing is run against the real home.

AC ids:
T6.AC1 = `uv run pytest tests/cli/test_install_user_setup.py -q` passes in full (acceptance check 3 of the source), including the three cases of `test_odd_orca_output_is_not_a_crash`; the output is saved in `./artifacts/t6-passing.log`.
T6.AC2 = `uv run pytest tests/issue_watch/test_find_orca_parity.py tests/observe/test_adapter.py -q` passes; in the parity file no test expects an exception from `_find_orca` for a malformed `topics` any more, and exactly one test pins the remaining difference.
T6.AC3 = `git diff -- src/superclaude/cli/issue_watch/launch.py` shows changes inside the docstring of `_lists_orca_cli` only.
T6.AC4 = `./artifacts/t6-by-hand.log` shows `understand-anything@ironclaude` added as `false` and `understand-anything@understand-anything` still `false`; the home in the command is the temporary folder.
T6.AC5 = The dependents of `_find_orca` keep working: `install_orca_skills` (`src/superclaude/cli/install_user_setup.py:352`) and the import in `src/superclaude/cli/observe/adapter.py:21`.
T6.AC6 = Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:249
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
Start sha: 3103ad59d287e9c1649380148a196a1742355dc2
Diff against the start snapshot: Run `git diff 3103ad59d287e9c1649380148a196a1742355dc2 -- src tests` from the repository root to read the increment (three tracked files): src/superclaude/cli/install_user_setup.py (in `_find_orca`: the walk over `topics` is now the `found = any(...)` line inside the `try`, `TypeError` joined the `except`, and the last test reads `found`), src/superclaude/cli/issue_watch/launch.py (the docstring of `_lists_orca_cli` only) and tests/issue_watch/test_find_orca_parity.py (module docstring, the table renamed from `_ORIGINAL_RAISES` to `_MALFORMED_TOPICS`, the new name `_ORIGINAL_ACCEPTS`, the old "original raises" test replaced by one test for the nine replies both reject and one test for the tenth, and a stale line reference removed from the docstring of the non-object top-level test). The test `test_odd_orca_output_is_not_a_crash` in tests/cli/test_install_user_setup.py was added by Task 2 and is unchanged here. The plan's line numbers for install_user_setup.py were read before Tasks 3 to 5 added lines, so the places are now further down. The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/artifacts/t6-passing.log (the full run of tests/cli/test_install_user_setup.py with one result line per test)
- .dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/artifacts/t6-parity.log (the run of the parity file and tests/observe/test_adapter.py, then `git diff` of launch.py)
- .dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/artifacts/t6-by-hand.log (the by-hand run: the temporary home, the settings file before, the command, the step's message and the `enabledPlugins` map afterwards)
- .dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-195735/artifacts/t6_run.sh and t6_by_hand.py (the script that produced the three logs and the small program the by-hand command runs; helper files of the evidence, not product files)
You may run read-only commands (`git diff`, `git status`, `grep`); never run anything against the real home folder.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it. Files this task added are untracked and are not in that diff; Read them from disk.

Codegraph context
index_state: fresh
checked_at: 2026-12-25T20:12:04Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: `_find_orca` has two users outside its own tests: `install_orca_skills` in the same file (calls it once and treats None as "Orca CLI not found; skipped"; unchanged) and src/superclaude/cli/observe/adapter.py, which imports it at line 21 and uses it as the default `discover` argument at line 352 (unchanged; its tests are in t6-parity.log). `launch.find_orca` in src/superclaude/cli/issue_watch/launch.py is a separate implementation that the parity test compares with it; no code line of that file changed. `superclaude install` reaches `install_orca_skills` through `install_user_setup` at src/superclaude/cli/main.py:249.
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
