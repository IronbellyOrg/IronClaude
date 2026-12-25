# Pinned default plugin and browser install

Parent: issue 1766 (audit follow-up: installer, doctor, gateway install, default user settings). Deliverable 3 of 11. Size: about 2.5 hours (a share of an estimate, not measured). State: ready.

## In plain words
Background: The IronClaude installer switches on a third-party plugin (Understand-Anything) by default and downloads a browser with a third-party program (Playwright), and neither is pinned (fixed to one exact version). So users can receive content that nobody here reviewed. Separately, unexpected output from the Orca program can crash one install step.
What each answer does: No answer needed.
Risks: The plugin's repository layout may not fit the pinned form, in which case the plugin cannot be pinned as planned; that is checked first, and the work stops and reports if it does not fit. Users will see these changes on purpose: the plugin's setting name changes to `understand-anything@ironclaude`; a user who switched the plugin off stays switched off; and an existing user who has the old, unpinned copy on keeps it beside the pinned one and sees a notice on every run until they remove it.

## What it delivers

The default Understand-Anything plugin comes from a reviewed, fixed commit without undoing anyone's opt-out; the browser download uses a fixed Playwright version (Playwright is the program that installs the browser); odd output from the Orca program no longer crashes the step.

Audit statements this settles:

- C-0390 (a third-party plugin is on by default with no pinned commit).
- C-0535 (browser setup runs a registry package with no fixed version).
- C-0534 (the Orca skill-list check can raise an error outside its `try` block).

## The rules

To pin means to name one exact version, so that the content cannot change without a change in IronClaude.

### Default plugin (C-0390, the unpinned default plugin)

**Today.** `understand-anything@understand-anything` is on by default (`user_settings_defaults.json:41`) and its marketplace entry has no fixed version (`:52-57`).

**Rule.** Move it into the pinned marketplace that already ships (`:59-87`), with `repo`, `ref` and a full 40-character `sha`. The default key becomes `understand-anything@ironclaude`. Remove the old plugin key and the old marketplace entry from the defaults.

**The user's choice is carried over by code that already exists.** `_RENAMED_PLUGINS` (`install_user_setup.py:51`) maps a new plugin id to its old one, and `:255-258` copies a `false`. Add one line to that map.

| Settings before | Settings after |
|---|---|
| Old key `false`, new key missing | New key added as `false`; the plugin is not installed |
| Old key missing, new key missing | New key added as `true` |
| Old key `true`, new key missing | New key added as `true`; the old key is **left as it is** and a notice is printed |
| New key present, any value | Neither key is changed |

The old `true` is left alone because the installer cannot tell whether it or the user wrote it. That is the documented rule for the earlier move of another plugin, Ponytail (`docs/getting-started/installation.md:496-505`), and a test holds it (`tests/cli/test_install_user_setup.py:286-300`). The cost: an existing user keeps the unpinned copy until they remove it. So whenever both ids are on, `install_plugins` prints: `understand-anything@understand-anything (not pinned) is still on beside the pinned copy. To keep only the pinned one: claude plugin marketplace remove understand-anything`.

**Where the notice is printed.** `install_plugins` returns early when everything is already installed (`install_user_setup.py:500-501`). The notice is printed before that return, so it appears on every later run while both copies are on. A test checks a second run.

**Check before building.** Both existing pinned entries use a source that names a whole repository (`user_settings_defaults.json:69-74`, `:79-84`). If this plugin sits in a subfolder of its repository, that form may not reach it. This was not verified. Checking it is the first step of the work; if the form does not fit, stop and report.

### What changes

- **Plugin:** as in "Default plugin" above. The person or agent doing it looks up the newest upstream release, reads what its hooks and scripts do at that commit, and records the tag, the commit and a one-paragraph review in the pull request. Keep the field order `source`, `repo`, `ref`, `sha`: a comment in the tests says an upstream monitor reads the fields in that order (`tests/cli/test_install_user_setup.py:157`).
- **Plugin notice:** printed before the "all installed" return (`install_user_setup.py:500-501`), so it also appears on a second run.
- **Browser (`install_user_setup.py:575`):** `playwright` becomes `playwright@<exact version>`, held in one named constant beside the other Playwright constants (`:62-74`).
- **Orca (`:309-312`):** the walk over `topics` moves inside the existing `try`, `TypeError` joins the caught errors, and entries that are not objects are skipped. The program is then treated as "not Orca", as other bad output already is.

## Files

Short file names are in `src/superclaude/cli/` unless a longer path is given. Line numbers are from the code at commit 62c0bbaaf.

- `user_settings_defaults.json`
- `install_user_setup.py`
- `docs/getting-started/installation.md` (the browser command at `:447`, the entry count at `:625`, table rows `:649` and `:653`, the paragraph at `:655`, and a short "moving from the unpinned copy" note like `:496-515`)
- `tests/cli/test_install_user_setup.py`

## Acceptance checks

1. `grep -n -A8 '"understand-anything"' src/superclaude/cli/user_settings_defaults.json` shows one entry, with a 40-character `sha`. `git ls-remote <repository> <tag>` prints the same commit.
2. The settings page says 28 entries and 1 marketplace, and names the new plugin id.
3. `uv run pytest tests/cli/test_install_user_setup.py -q` passes.
4. On a throwaway workspace, not on this machine: a fresh install lists `understand-anything@ironclaude`, and the plugin loads in Claude Code.

## Failing-first tests

A failing-first test fails on today's code and passes after the fix; a guard test already passes today. All of these tests go in `tests/cli/test_install_user_setup.py`.

| Test | Asserts |
|---|---|
| `test_defaults_ship_understand_anything_pinned` | The new key is in the defaults, its catalog entry has a tag and a 40-character commit, and `Lum1104` appears nowhere outside the catalog |
| `test_understand_anything_opt_out_survives_the_move` | The four rows of the settings table under "Default plugin" above |
| `test_both_copies_on_prints_how_to_remove_the_unpinned_one` | With both ids on, the plugin step prints the notice and runs no command against the old id. It prints the notice again on a second run, when everything is already installed |
| `test_playwright_installer_is_version_pinned` | The command matches `playwright@<digits>.<digits>.<digits>` |
| `test_odd_orca_output_is_not_a_crash` (`topics` is `null`, a number, or a list of strings) | The step returns success with "Orca CLI not found" |

Existing assertions to update in the same change: `:693` and `:697` (old marketplace and old id) and `:1215` (unpinned command).

## Safety rules for this work
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Every run and every test uses a temporary HOME under the test's temporary folder, and sets every other path override the code reads (`CLAUDE_CONFIG_DIR` and the like) before the code under test is imported. Never run `superclaude install` on the shared development machine at all.
- No test uses the network, Docker or the real `claude` program. `superclaude install`, `update` and `doctor` are never run by hand on this machine.
- Failing first: run the new tests before the fix, and paste the failing lines into the pull request. Tests marked "guard" pass today and only stop a later mistake.
- New tests go in new files where possible (the tests above belong in the existing file named there). Nobody edits `tests/unit/test_cli_install.py`, which several other open issues name (`.dev/issues/1766/gate-facts.md`, "Same work elsewhere").
- This work edits `install_user_setup.py` after deliverable 2 (Safe settings rewrite and hook-script copy) changed how it writes settings. When a later deliverable edits a shared file writer or the shared function that starts programs, the safety tests of the earlier deliverables are run again and named in the pull request.
- Merge `origin/integration` (the development branch) before each commit, because issue 1793 shares `tests/unit/test_cli_install.py` and issue 1170 plans a change to `main.py`.
- Write your own entry in `CHANGELOG.md` as the last commit, after taking in the newest development branch.
- Close this issue with three things: the failing lines from before the fix, the passing run after it, and the result of the by-hand check.

## Needs first

Deliverable 2 (Safe settings rewrite and hook-script copy) must be done first, because it edits the same file, `install_user_setup.py`. The check described under "Check before building" (whether the plugin fits the pinned-source form) must also be made before anything is built.

## May run in parallel with

This work may run in parallel with these deliverables:

- Deliverable 1 (Safe skill reinstall)
- Deliverable 4 (Pinned gateway files)
- Deliverable 5 (Honest and safer MCP setup)
- Deliverable 6 (`update`, `--list` and `doctor` without crashes)
- Deliverable 7 (Small guards and missing warnings)
- Deliverable 9 (Hand-added `codebase-memory-mcp` entry)
- Deliverable 10 (Remove unused code)

It may not run in parallel with these, because they share files:

- Deliverable 2 (Safe settings rewrite and hook-script copy) goes before this work: shares `install_user_setup.py`.
- Deliverable 8 (Dangerous-mode prompt default) goes after this work: shares `user_settings_defaults.json`, `docs/getting-started/installation.md` and `tests/cli/test_install_user_setup.py`.
- Deliverable 11 (One copy loop) goes after this work: shares `install_user_setup.py`.

`CHANGELOG.md` is shared by every deliverable: each adds its entry as its last commit, after taking in the newest development branch.

## Not part of this

- The default that switches off the dangerous-mode permission prompt, `skipDangerousModePermissionPrompt: true` (`user_settings_defaults.json:9`), is in a file this work edits. The owner's answer on it is pending, so this work must leave that line alone. It is handled by deliverable 8 (Dangerous-mode prompt default).
- The old plugin key that is set to `true` in a user's settings is not removed, for the reason given under "Default plugin".
- Pinning the other unpinned MCP packages (MCP servers are helper programs that Claude Code can start and talk to), such as `@playwright/mcp@latest` (`install_mcp.py:54`), is left out on purpose. No audit statement covers them.
- Not checked: whether the plugin's repository layout fits the pinned-source form.
- Not checked: the latest release and the licence of the two third-party projects involved in issue 1766.
- Not checked: no test, lint or installer was run while this work was specified, and none of the commands above were run.

## Revision 1

- Replaces package: TASK-WF-plan03PinnedPlug-20261225-190230 (archived under .dev/tasks/archive/TASK-WF-plan03PinnedPlug-20261225-190230/)
- Review report: .dev/tasks/archive/TASK-WF-plan03PinnedPlug-20261225-190230/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan03PinnedPlug-20261225-195407 (archived under .dev/tasks/archive/TASK-WF-plan03PinnedPlug-20261225-195407/)
- Review report: .dev/tasks/archive/TASK-WF-plan03PinnedPlug-20261225-195407/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
