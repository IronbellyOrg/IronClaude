---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-plan03PinnedPlug-20261225-195735
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Pinned default plugin and browser install (sub-issue 1801 of issue 1766)

Source: ./source.md
Goal: The default Understand-Anything plugin is installed from one reviewed, fixed commit without undoing anyone's opt-out; the browser download uses one fixed Playwright version; odd output from the Orca program no longer crashes the Orca step.

## Constraints

- Delivery files: `src/superclaude/cli/user_settings_defaults.json`, `src/superclaude/cli/install_user_setup.py`, `src/superclaude/cli/issue_watch/launch.py` (one docstring only), `docs/getting-started/installation.md`, `tests/cli/test_install_user_setup.py`, `tests/issue_watch/test_find_orca_parity.py` and `CHANGELOG.md`. `tests/unit/test_cli_install.py` and `src/superclaude/cli/main.py` are not edited.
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

## Phase 1: Review of the commit to pin

## Task 1: Review the plugin at the commit to pin and record the result

Read the Understand-Anything plugin at tag `v2.10.6` of `https://github.com/Lum1104/Understand-Anything.git` and write the result to `./artifacts/t1-plugin-review.md`. This is the source's "looks up the newest upstream release, reads what its hooks and scripts do at that commit, and records the tag, the commit and a one-paragraph review".

How to read it: `git ls-remote https://github.com/Lum1104/Understand-Anything.git refs/tags/v2.10.6` for the commit, and a shallow fetch of that one commit into a new, empty folder made with `mktemp -d` outside this checkout. Nothing from that folder is executed, installed or copied into this repository.

The review file holds:

- the tag, the 40-character commit and the output line of the `git ls-remote` command above;
- the path of the plugin inside the repository as its `.claude-plugin/marketplace.json` gives it, and the name, version and licence of `understand-anything-plugin/.claude-plugin/plugin.json`;
- the list of every hook the plugin registers (event and command) and every script those hooks start, each with one line on what it does: which files it reads or writes, whether it starts other programs, and whether it uses the network;
- one paragraph that states the result of the review in plain words;
- a line that says whether a tag newer than `v2.10.6` exists today. A newer tag is recorded and not taken.

Acceptance criteria:
- `./artifacts/t1-plugin-review.md` exists and holds every item listed above; the commit in it is `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370` and equals the commit the `git ls-remote` line shows.
- When the `git ls-remote` line shows another commit for `v2.10.6`, or the plugin is not in the subfolder `understand-anything-plugin` at that commit, or a hook does something the reviewer would not accept on a user's machine (for example sends file content to a network address or changes files outside the project and the plugin's own data), the task stops here and the finding is reported to the coordinator; no later task starts.
- `git status --short` shows no change outside `./artifacts/` of this package.

## Phase 2: Failing-first tests

## Task 2: Add the six new tests and record that they fail on today's code

Depends on: Task 1

Add six tests to `tests/cli/test_install_user_setup.py` (the five of the source's "Failing-first tests" table and one the coordinator asked for), run them once against the unchanged code and save the output. Every test uses a home under pytest's `tmp_path`, replaces `shutil.which` and `subprocess.run` as seen by `superclaude.cli.install_user_setup` (as the tests at `:670-712` and `:1197-1219` do), and uses no network and no real program.

Add the constant `UNDERSTAND_ANYTHING_SHA = "526d0b2a29bb4d63855e4f11e1bb2d9f6d219370"` with a comment naming upstream tag `v2.10.6`, beside `PONYTAIL_SHA` (`:119`) and `TYPESAFE_SHA` (`:149`).

The tests, by name:

- `test_defaults_ship_understand_anything_pinned`: in the defaults file, `enabledPlugins` holds `understand-anything@ironclaude` as `true` and does not hold `understand-anything@understand-anything`; `extraKnownMarketplaces` has no `understand-anything` entry; the catalogue has exactly one entry named `understand-anything`, whose `source` read as an ordered list of pairs is `source` = `git-subdir`, `url` = `https://github.com/Lum1104/Understand-Anything.git`, `path` = `understand-anything-plugin`, `ref` = `v2.10.6`, `sha` = `UNDERSTAND_ANYTHING_SHA`; its description ends with ` v2.10.6, pinned by IronClaude`; and the text `Lum1104` appears nowhere in the defaults outside the catalogue.
- `test_understand_anything_opt_out_survives_the_move`: the four rows of the source's settings table, each on its own home, through `apply_settings_defaults`. Old key `false` and new key missing: the new key is added as `false`, the old key stays `false`, and `install_plugins` then runs no install command for `understand-anything@ironclaude`. Both keys missing: the new key is added as `true`. Old key `true` and new key missing: the new key is added as `true` and the old key stays `true`. New key present (once as `false` beside an old `true`, once as `true` beside an old `false`): neither key changes. In every row a second `apply_settings_defaults` answers "already present".
- `test_both_copies_on_prints_how_to_remove_the_unpinned_one`: with both ids `true` in settings, the message of `install_plugins` holds the exact sentence `understand-anything@understand-anything (not pinned) is still on beside the pinned copy. To keep only the pinned one: claude plugin marketplace remove understand-anything`, and no recorded command holds `understand-anything@understand-anything`, `Lum1104` or the words `marketplace remove`. Then the home is put into the state "everything installed" (the catalogue registered from the catalogue folder in `plugins/known_marketplaces.json`, every wanted plugin in `plugins/installed_plugins.json` at user scope, the pinned ones at their pinned commit) and `install_plugins` runs again: no command is recorded, the message holds "already installed" and it holds the same sentence again. With the old id `true` and the new id `false`, and with the old id absent, the message does not hold the sentence.
- `test_plugins_move_understand_anything_to_its_pin`: modelled on `test_plugins_move_typesafe_to_its_pin` (`:746-768`). Only `understand-anything@ironclaude` is on, the catalogue is registered, and the plugin is recorded at user scope at another 40-character commit: the recorded commands are exactly the catalogue update and `plugin update understand-anything@ironclaude --scope user`. Recorded at `UNDERSTAND_ANYTHING_SHA`, no command is recorded. This shows the entry's `sha` is read by the same code as the other pins (`src/superclaude/cli/install_user_setup.py:457-461`), so the different source form cannot drop the pin unnoticed.
- `test_playwright_installer_is_version_pinned`: with no Chromium present on Linux (the `linux_without_chrome` fixture), the one recorded command is `npx -y <package> install chromium --no-shell` where the package matches `playwright@<digits>.<digits>.<digits>` in full.
- `test_odd_orca_output_is_not_a_crash`: parametrized over three probe replies with exit code 0 whose `topics` is `null`, a number, and a list of strings; a candidate program is found on the path for both names; `install_orca_skills` on a home without the three guides returns success with the message `⏭️  Orca skills: Orca CLI not found; skipped`, and no install command is recorded.

Acceptance criteria:
- `tests/cli/test_install_user_setup.py` holds the six tests named above and the constant; no test reads or writes outside `tmp_path` and none uses the network.
- `./artifacts/t2-failing.log` holds the output of one `uv run pytest tests/cli/test_install_user_setup.py -q` run restricted to the six new tests, on the code before Tasks 3 to 6, and shows every one of them failing (for the parametrized Orca test, all three cases).
- No line of the file outside the six new tests and the new constant is changed in this task.

## Phase 3: Pinned plugin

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

Acceptance criteria:
- `grep -n -A8 '"understand-anything"' src/superclaude/cli/user_settings_defaults.json` shows one entry, and its `sha` line holds the 40-character commit `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370` (acceptance check 1 of the source; the second half of that check, the `git ls-remote` line, is in `./artifacts/t1-plugin-review.md`).
- `grep -c "Lum1104" src/superclaude/cli/user_settings_defaults.json` prints 1, and `git diff -- src/superclaude/cli/user_settings_defaults.json` shows no change to the line of `skipDangerousModePermissionPrompt`.
- `uv run pytest tests/cli/test_install_user_setup.py -q -k "(defaults or opt_out or pin or plugins or skill_creator) and not playwright"` passes, including `test_defaults_ship_understand_anything_pinned`, `test_understand_anything_opt_out_survives_the_move`, `test_plugins_move_understand_anything_to_its_pin`, `test_plugins_install_missing_enabled_defaults` and the Ponytail and TypeSafe tests at `:122-176` and `:282-323`; `test_both_copies_on_prints_how_to_remove_the_unpinned_one` may still fail until Task 4.
- The dependents keep working: `apply_settings_defaults` (`src/superclaude/cli/install_user_setup.py:243-307`) and `install_plugins` (`:425-558`) are unchanged in this task apart from the one map entry.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:249

## Task 4: Print how to remove the unpinned copy while both copies are on

Depends on: Task 3

In `install_plugins` of `src/superclaude/cli/install_user_setup.py` (`:425-558`): when the user's settings hold both `understand-anything@ironclaude` and `understand-anything@understand-anything` as `true`, the step's message ends with one more line that holds this sentence exactly:

`understand-anything@understand-anything (not pinned) is still on beside the pinned copy. To keep only the pinned one: claude plugin marketplace remove understand-anything`

Rules:

- The two ids are read from the `enabled` map the function already builds (`:441-444`); the old id comes from `_RENAMED_PLUGINS`, not from a second copy of the text.
- The line is added on every return after that map is built: the "already installed" return (`:519-520`), the failure return (`:553-557`) and the success return (`:558`). So it appears on every later run while both copies are on.
- The return for a machine without the `claude` program (`:434-436`) is before the settings are read and stays as it is: the sentence names a `claude` command, which such a machine cannot run.
- The step's first value stays `True` in every case, and no command is built for the old id or its marketplace.
- The Ponytail pair of `_RENAMED_PLUGINS` prints nothing: the source asks for this notice for Understand-Anything only.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_user_setup.py -q -k "both_copies or plugins"` passes, including `test_both_copies_on_prints_how_to_remove_the_unpinned_one` with its second run.
- With only one of the two ids `true`, the message of `install_plugins` is the same text as before this task (the existing tests from `:670` that compare whole messages or message starts still pass unchanged).
- The dependent `install_user_setup` (`src/superclaude/cli/install_user_setup.py:663-674`) is unchanged and still joins the step messages with line breaks.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:249

## Phase 4: Browser download and Orca check

## Task 5: Download the browser with one fixed Playwright version

Depends on: Task 4

In `src/superclaude/cli/install_user_setup.py`:

- Add one named constant for the Playwright version, `1.66.1`, beside the other Playwright constants (`:62-74`), with a one-line comment that says it is the version of the `playwright` package the browser download runs.
- In `_install_chromium` (`:583-608`), the command at `:594` names the package as `playwright@` followed by that constant. Nothing else of the command, its environment or its working folder changes.

In `tests/cli/test_install_user_setup.py`, the expected command at `:1215` becomes the pinned form, built from the module's constant.

Acceptance criteria:
- `uv run pytest tests/cli/test_install_user_setup.py -q -k "playwright"` passes, including `test_playwright_installer_is_version_pinned` and `test_playwright_browser_installs_chromium_when_none`.
- `grep -n '"playwright"' src/superclaude/cli/install_user_setup.py` prints nothing: the bare package name is no longer an argument of a command.
- The only caller, `configure_playwright_browser` (`src/superclaude/cli/install_user_setup.py:611-660`), is unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:249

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

Acceptance criteria:
- `uv run pytest tests/cli/test_install_user_setup.py -q` passes in full (acceptance check 3 of the source), including the three cases of `test_odd_orca_output_is_not_a_crash`; the output is saved in `./artifacts/t6-passing.log`.
- `uv run pytest tests/issue_watch/test_find_orca_parity.py tests/observe/test_adapter.py -q` passes; in the parity file no test expects an exception from `_find_orca` for a malformed `topics` any more, and exactly one test pins the remaining difference.
- `git diff -- src/superclaude/cli/issue_watch/launch.py` shows changes inside the docstring of `_lists_orca_cli` only.
- `./artifacts/t6-by-hand.log` shows `understand-anything@ironclaude` added as `false` and `understand-anything@understand-anything` still `false`; the home in the command is the temporary folder.
- The dependents of `_find_orca` keep working: `install_orca_skills` (`src/superclaude/cli/install_user_setup.py:352`) and the import in `src/superclaude/cli/observe/adapter.py:21`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:249

## Phase 5: Documentation and release note

## Task 7: Bring the installation guide in line with the pins

Depends on: Task 6

In `docs/getting-started/installation.md`:

- `:447`: the browser command reads `npx -y playwright@1.66.1 install chromium --no-shell`.
- A new paragraph headed **Understand-Anything.**, placed beside the TypeSafe and Ponytail paragraphs (`:451-466`): `understand-anything@ironclaude` is Understand-Anything v2.10.6 from `Lum1104/Understand-Anything`, pinned to commit `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370` and installed through the same `ironclaude` marketplace; one or two sentences on what its hooks do, taken from `./artifacts/t1-plugin-review.md`; and how to opt out (`"understand-anything@ironclaude": false` under `enabledPlugins`).
- A short note headed **Moving from the unpinned `understand-anything@understand-anything`.**, modelled on the Ponytail note at `:496-515`: earlier versions installed the unpinned copy; the next `superclaude install` or `superclaude update` adds the pinned `understand-anything@ironclaude` beside it unless the old key is `false`, in which case the new key is added as `false`; the installer leaves the old copy alone because it cannot tell who added it, and prints a line on every run while both are on; `claude plugin marketplace remove understand-anything` keeps only the pinned copy.
- `:625`: the count reads 28 entries, with 9 plugins and 1 marketplace.
- `:649`: the row names `enabledPlugins.understand-anything@ironclaude`, value `true`, with the note "Pinned; see the Understand-Anything paragraph above".
- `:653`: the row for `extraKnownMarketplaces.understand-anything` is removed.
- `:655`: the pins named in the paragraph on the `ironclaude` marketplace are Ponytail, TypeSafe and Understand-Anything.

Acceptance criteria:
- The settings section says 28 entries and 1 marketplace and names `understand-anything@ironclaude` (acceptance check 2 of the source); the rows of the table add up to that count (10 top-level keys, 3 `env` names, 5 `modelSettings` models, 9 plugins, 1 marketplace).
- `grep -n "understand-anything@understand-anything" docs/getting-started/installation.md` prints only lines of the new "Moving from the unpinned" note, and `grep -n "npx -y playwright " docs/getting-started/installation.md` prints nothing.
- The new paragraph claims nothing about the plugin's hooks that `./artifacts/t1-plugin-review.md` does not say, and does not say that the pinned install was tried on a real workspace.
- `git diff --stat -- docs/` lists `docs/getting-started/installation.md` and no other file.

## Task 8: Add the changelog entry

Depends on: Task 7

Add one entry under `## [Unreleased]` in `CHANGELOG.md`, above the entry at `:7-19` and in its style (a `###` heading that names sub-issue 1801 and issue 1766, then bullets). It states what a user will see:

- The default Understand-Anything plugin is now `understand-anything@ironclaude`, installed at tag v2.10.6 (commit `526d0b2a29bb4d63855e4f11e1bb2d9f6d219370`) through the pinned `ironclaude` marketplace; the defaults no longer add the `understand-anything` marketplace.
- A user who switched the old id off stays switched off: the new key is added as `false`.
- A user who has the old, unpinned copy on keeps it beside the pinned one and sees a line on every run that names `claude plugin marketplace remove understand-anything`; the installer never removes the old copy itself.
- The browser download runs `playwright@1.66.1` instead of whatever version the registry serves that day.
- Odd output from a program named `orca` or `orca-ide` no longer ends the Orca step in a traceback; the program is treated as not being Orca.

Acceptance criteria:
- `CHANGELOG.md` has one new entry under `## [Unreleased]` that names sub-issue 1801 and states each point above; no other entry is changed.
- The entry makes no claim beyond what Tasks 3 to 7 changed: it does not say the pinned install was tried on a real workspace, that the old copy is removed, or that other packages are pinned.
