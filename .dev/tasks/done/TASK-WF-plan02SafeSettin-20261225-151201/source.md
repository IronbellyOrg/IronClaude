# Safe settings rewrite and hook-script copy

Parent: issue 1766 (audit follow-up: installer, doctor, gateway install, default user settings). Deliverable 2 of 11. Size: about 3.5 hours (a share of an estimate, not measured). State: ready.

## In plain words
Background: The IronClaude installer rewrites the user's `settings.json` (Claude Code's settings file, which can hold keys). Today the rewrite can make a private file readable by every user of the machine, one backup can silently overwrite another, and a file that is not valid text ends in a crash. Updating a hook script (a small script that Claude Code runs at set moments) that is a link also overwrites the user's own file behind the link without keeping a copy.
What each answer does: No answer needed.
Risks: A mistake here touches the user's settings, so the failure paths are tested. Users will see these changes on purpose: a linked `settings.json` is no longer replaced by a plain file, and if the link points to a read-only place the step now fails with a message; a new `settings.json` stays private (mode 600, readable only by its owner); and a linked hook script's old content is saved before it is updated. The installer does not repair files that an earlier install already made readable by others. Accepted limits: settings backups are never deleted, so they pile up and each can hold keys; two installers started in the same instant can choose the same backup name, and then the second one fails (running it again is enough); and running the installer with `sudo` (as the system administrator) in the user's home is unsupported, because new files would belong to the administrator and a private `settings.json` would lock the user out (the release note says this is unsupported).

## What it delivers

Rewriting `settings.json` never loses the original, never makes the file or its backup more readable, keeps a link a link, and reports a file it cannot read. Updating a linked hook script saves the old content first.

Audit statements this settles:

- C-0435 (the settings rewrite drops the file's permission bits).
- C-0436 (the backup name is only exact to the second and is not checked for a collision).
- C-0528 (an unreadable settings file, one that is not valid UTF-8, crashes the hook merge).

It also settles the linked hook-script fault described below, which is outside the 38 audit statements.

## The rules

Two design rules apply:

- **Fix the shared function, not each caller.** The hook merge, the rules step, the defaults step, the browser step and the marketplace file all write through one function (`install_hooks.py:516`), so one change there covers them all.
- **Never merge the file-writing helpers here.** Issue 1773 owns that merge. This work corrects their behaviour and leaves them where they are.

Terms used below. **Mode 600 and mode 644** are file permissions: with 600 only the file's owner can read it, with 644 every user of the machine can read it. A **symbolic link** (or just "link") is a file-system entry that points to another file or folder; a **dangling link** points to something that does not exist, and a **live link** points to something that does. The **umask** is the system's default-permission mask, which decides the mode of a newly created file. A **swap** means the new copy is made completely first, and only then takes the old copy's place by renaming.

### Settings backup

**Today.** The backup name is exact to the second and is never checked (`install_hooks.py:535-538`), so the copy at `:346` can replace an earlier backup. `install_user_setup.py:165` uses the same name maker.

**Name rule.** Delete `_backup_path`. Both callers use `_backup_target` from `install_keep.py:32-39`, which produces the same name and adds `-2`, `-3` when it is taken. Where a step prints a `Backup: <path>` line today, it keeps doing so. The rules step gets a backup path back today and drops it (`install_user_setup.py:160-169`); it now prints that path too.

**A third writer has the same fault.** `retention.py:165-166` also copies `settings.json` to an unchecked per-second name. `superclaude install` runs it (`install_ccsession.py:105-121`) before the hook step (`main.py:222-230`). It is a script inside a skill, run on its own rather than as part of the package, so it gets the same short "add a number while the name exists" loop.

**Privacy rule: a backup is private from the moment it exists.** `copy2`, the standard copy function, writes the content first and sets the mode last, so today a private file's backup is briefly readable by others. All three settings writers (`install_hooks.py:346`, `install_user_setup.py:166`, `retention.py:166`) therefore create the backup file with mode 600 and "only if new" (`touch(mode=0o600, exist_ok=False)`) before `copy2` runs. The finished backup has the original's mode, as today. The rule also holds when the settings file is later refused as malformed, because the hook step copies before it reads the content (`install_hooks.py:342-364`).

**Cleanup rule.** If the copy fails, the writer deletes only the backup file that this run created, reports the failure and does not write the settings file. If the name was already taken, including by a dangling link, the writer reports that and deletes nothing.

**Result.** The earliest backup of a run holds the bytes the file had before the run. No backup is overwritten by a later step.

### Settings permissions

**Today.** The temporary file is created with the default mode (`install_hooks.py:523`) and then replaces the user's file, so mode 600 becomes 644.

**Rule.** Inside `_atomic_write_json`, follow what `retention.py:160-177` already does:

| Case | Required behaviour |
|---|---|
| The file exists | The new file has exactly the old file's permission bits, whatever the umask is |
| The file does not exist | It is created with mode 600, because a settings file can hold keys under `env` |
| The path is a symbolic link | The link stays a link and the file it points to is rewritten |
| The path is a link whose target, or the target's folder, does not exist | The link is resolved first, the real target's missing parent folder is created, and the file is written there with mode 600 |
| The write or the swap fails | The original is unchanged and the temporary file is removed, as today (`:525-532`) |

**Temporary file.** The order is fixed:

1. Create it with `tempfile.mkstemp(prefix=".settings.json.tmp.", dir=<folder of the resolved target>)`. This gives a private file (mode 600) with a random name. The prefix keeps an existing test working that looks for leftovers by that name (`tests/cli/test_install_hooks.py:524`). `retention.py:168` already uses the same call.
2. Write the content.
3. Apply the old file's mode with `os.chmod`, as `retention.py:173` does. A new file stays at 600.
4. Swap it in with `os.replace`.

The content is therefore private until it is complete, whatever the final mode is.

**Missing folder behind a link.** Today `install_hooks.py:332` and `install_user_setup.py:162` create only the link's own folder. The writers now resolve the link first and create the real target's parent folder, as `retention.py:161` and `:167` already do.

Two deliberate effects to state in the pull request:

- When `settings.json` is missing, `retention.py` creates it with mode 600 and the hook step then loosens it to 644. After the fix it stays 600.
- A linked `settings.json` is no longer replaced by a plain file. If the link points to a read-only place, the step now fails with a message instead of quietly breaking the link.

**Files that an earlier install already widened.** The installer keeps a file's mode, so it does not repair a file that an earlier install changed from 600 to 644. It cannot tell a widened 644 from a chosen 644, so a chosen 644 stays 644. The release note says so and gives this command: `chmod 600 ~/.claude/settings.json ~/.claude/settings.json.bak.*`.

**Unreadable file (C-0528, the crash on a file that is not valid UTF-8).** `install_hooks.py:356` catches only broken JSON, so a file that is not valid UTF-8 ends in a traceback. `_load_settings` has the same gap (`install_user_setup.py:153`), and `_run_step` does not help because it catches only operating-system errors (`main.py:21-24`). Both must catch `(OSError, ValueError)`, which covers bad UTF-8 and bad JSON. They keep today's wording: "refusing to write" with the backup path, and "left untouched".

A refusal means only that the **settings file** is unchanged. The rules step copies its rule files before it reads the settings (`install_user_setup.py:175-185`), so the message and the tests speak of the settings file, not of the whole step.

### Hook-script copy (outside the 38 audit statements)

**Origin.** This fault is not one of the 38 audit statements. The fault-finder (a separate check of the drafts behind the specification for this work) found it.

**Today.** `update` and `--force` copy hook scripts with `copy2`, which follows a link at `~/.claude/hooks/<name>.sh` (`install_hooks.py:288-295`). It overwrites the file behind the link, keeps no copy, and makes that file executable. A dangling link passes the existence test at `:288`, so even a plain install can create a file outside the hooks folder.

**Rule.** Before the hook step writes to a destination that is a symbolic link, it calls the existing `backup_if_differs(src, dest_file)` inside the existing `try`.

| Destination | Required behaviour |
|---|---|
| A live link, with `--force` or `update` | The link stays a link and the file behind it is updated, as today. A file that differs is saved first, and the saved path is printed |
| A live link, without `--force` | Skipped, as today |
| A dangling link, with or without `--force` | Nothing is written, and that script is reported as failed |
| A live link whose file cannot be saved first | Nothing is written, and that script is reported as failed |

In every case the other scripts are still installed. Ordinary hook files are still overwritten with no copy, as the comment at `install_keep.py:8-9` says. Update that comment to name this exception for links.

### What changes

- **Backup names, privacy and cleanup:** as in "Settings backup" above, at all three settings writers. In the hook step, the line that creates the private backup sits inside the existing `try` at `install_hooks.py:345`, so a taken name is reported.
- **Temporary file, mode and links:** as in "Settings permissions" above.
- **Rules step:** it prints the settings backup path that it drops today (`install_user_setup.py:160-169`).
- **Linked hook scripts:** as in "Hook-script copy" above.
- **Existing test renamed:** `test_backup_path_format` (`tests/cli/test_install_hooks.py:533`) is pointed at `_backup_target` and gets a name without `_backup_path` in it. Otherwise acceptance check 3 could never print nothing.

**When users get the `retention.py` fix.** The installer runs the script from the installed skill folder (`install_ccsession.py:105-114`), and a plain `install` skips an existing folder (`install_skills.py:102-104`). The fix therefore reaches an existing installation with `superclaude update` or `superclaude install --force`, not with a plain `install`. The plan, the pull request and the changelog say so.

**Release note.** It says that earlier installs may have left `settings.json` and its backups readable by other users of the machine, that the installer does not repair this, and that `chmod 600 ~/.claude/settings.json ~/.claude/settings.json.bak.*` does.

## Files

Short file names are in `src/superclaude/cli/` unless a longer path is given. The short name `retention.py` means `src/superclaude/skills/ccsession-tag/retention.py`. Line numbers are from the code at commit 62c0bbaaf.

- `install_hooks.py`
- `install_user_setup.py`
- `retention.py`
- `install_keep.py` (only the comment at `:8-9`)
- `docs/getting-started/upgrading.md` (line 69: add that a number is added when two backups fall in one second)
- `tests/cli/test_install_hooks.py` (its backup-name test at `:533-539` imports the function being removed)
- new `tests/cli/test_settings_write_safety.py`

Run `make sync-dev` after the change to `retention.py`, and do not stage `.claude/`.

## Acceptance checks

By-hand checks use this throwaway home first:

```bash
T=$(mktemp -d); mkdir -p "$T/.claude/skills" "$T/.claude/hooks"
echo '{"keep": 1}' > "$T/.claude/settings.json"; echo mine > "$T/.claude/hooks/mine.sh"
```

1. This prints `600`, then a backup whose content is `{"keep": 1}`:

```bash
chmod 600 "$T/.claude/settings.json"
HOME="$T" uv run python -c "
from pathlib import Path
from superclaude.cli.install_hooks import install_hooks
from superclaude.cli.install_user_setup import install_rules, apply_settings_defaults
home = Path('$T')
install_hooks(home / '.claude/settings.json'); install_rules(home); apply_settings_defaults(home)"
stat -c %a "$T/.claude/settings.json"
ls "$T/.claude" | grep bak; cat "$(ls "$T"/.claude/settings.json.bak.* | head -1)"
```

2. `uv run pytest tests/cli/test_settings_write_safety.py tests/cli/test_install_hooks.py tests/cli/test_install_user_setup.py tests/cli/test_install_keep.py -q` passes.
3. `grep -rn "_backup_path" src/ tests/` prints nothing.

## Failing-first tests

A failing-first test fails on today's code and passes after the fix; a guard test already passes today. All of these tests go in `tests/cli/test_settings_write_safety.py`.

| Test | Asserts |
|---|---|
| `test_two_writes_in_one_second_keep_both_backups` | With the clock frozen, the hook merge and then the defaults step leave two backups; the first holds the original bytes and the second ends in `-2` |
| `test_three_writes_in_one_second_number_the_backups` | With the clock frozen, three writes leave three backups: no suffix, `-2` and `-3`, in that order |
| `test_retention_script_does_not_overwrite_a_backup` | With the clock frozen and that second's backup name taken, `retention.py`'s `write_settings` writes a new `-2` file and leaves the existing one unchanged |
| `test_backup_is_private_during_the_copy` (each of the three writers, and the hook step with a malformed settings file) | When `copy2` starts, the backup file already exists with mode 600 |
| `test_failed_backup_copy_leaves_no_partial_backup` (each writer) | The copy raises after writing some bytes: no file named like a backup is left from this run, earlier backups are unchanged, the settings file is unchanged and the result is a failure |
| `test_occupied_backup_name_is_reported` (a dangling link holds the name) | The failure is reported, the link is not deleted, and nothing is written at its target |
| `test_rewrite_keeps_the_file_mode` (600, 640 and 644, each under umask 022 and 077) | The mode after the rewrite equals the mode before, so a chosen 644 stays 644. The cases that do not match today's umask result fail first; the rest are guards |
| `test_new_settings_file_is_private` | A settings file the installer creates has mode 600 |
| `test_temporary_file_is_never_more_readable` | The temporary file has mode 600 until its content is complete, even when the final mode is 644. At the moment of the swap (`os.replace` wrapped by the test) it has the original's mode |
| `test_linked_settings_file_stays_a_link` | The link is still a link and the file behind it has the new content |
| `test_settings_link_with_a_missing_target_folder` | The target's folder and the target file are created, the file has mode 600, and the link is still a link |
| `test_hook_merge_reports_a_file_that_is_not_utf8` | `install_hooks` returns `False` with "refusing to write" and the backup path; the settings file's bytes are unchanged |
| `test_user_setup_reports_a_file_that_is_not_utf8` | `apply_settings_defaults` and `install_rules` return `False` with "left untouched"; the settings file's bytes are unchanged. The test makes no claim about rule files |
| `test_rules_step_prints_its_settings_backup` | The output of `install_rules` holds the path of the settings backup it made |
| `test_linked_hook_script_is_saved_then_updated` | A live link with `--force`: the link is kept, the old content is in the saved copy, the saved path is printed, and the result is success |
| `test_dangling_hook_script_link_is_reported_as_failed` | The script is reported as failed, nothing is created at the link's target, and the other scripts are installed |

## Safety rules for this work
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. Every run and every test uses a temporary HOME under the test's temporary folder, and sets every other path override the code reads (`CLAUDE_CONFIG_DIR` and the like) before the code under test is imported. Never run `superclaude install` on the shared development machine at all.
- No test uses the network, Docker or the real `claude` program. `superclaude install`, `update` and `doctor` are never run by hand on this machine.
- Failing first: run the new tests before the fix, and paste the failing lines into the pull request. Tests marked "guard" pass today and only stop a later mistake.
- New tests go in new files where possible. Nobody edits `tests/unit/test_cli_install.py`, which several other open issues name (`.dev/issues/1766/gate-facts.md`, "Same work elsewhere").
- When a later deliverable of issue 1766 edits a shared file writer or the shared function that starts programs, the safety tests of the earlier deliverables (including the ones added here) are run again and named in the pull request.
- Merge `origin/integration` (the development branch) before each commit, because issue 1793 shares `tests/unit/test_cli_install.py` and issue 1170 plans a change to `main.py`.
- Write your own entry in `CHANGELOG.md` as the last commit, after taking in the newest development branch.
- Close this issue with three things: the failing lines from before the fix, the passing run after it, and the result of the by-hand check.

## Needs first

Nothing has to happen before this work starts. Because issues 1773 and 1775 concern `install_hooks.py`, check them before starting.

## May run in parallel with

This work may run in parallel with these deliverables:

- Deliverable 1 (Safe skill reinstall)
- Deliverable 4 (Pinned gateway files)
- Deliverable 5 (Honest and safer MCP setup)
- Deliverable 6 (`update`, `--list` and `doctor` without crashes)
- Deliverable 7 (Small guards and missing warnings)
- Deliverable 9 (Hand-added `codebase-memory-mcp` entry)

It may not run in parallel with these, because they share files, and this work goes first:

- Deliverable 3 (Pinned default plugin and browser install): shares `install_user_setup.py`.
- Deliverable 10 (Remove unused code): shares `install_hooks.py` and `tests/cli/test_install_hooks.py`.
- Deliverable 11 (One copy loop): shares `install_user_setup.py` and `install_keep.py`.

Deliverable 8 (Dangerous-mode prompt default) comes later anyway, because it waits for deliverable 3. `CHANGELOG.md` is shared by every deliverable: each adds its entry as its last commit, after taking in the newest development branch.

## Not part of this

- A lock between two installers is left out on purpose.
- Refusing a linked hook script is left out on purpose. It would make `update` fail for people who link their hook scripts on purpose. Saving a copy first stops the loss without that.
- Deleting old settings backups is not done here. Deleting recovery copies needs its own decision.
- The merge of the file-writing helpers and the removal of the plugin-copy fallback belong to issues 1773 and 1786. Four audit statements are handed over there and stay open on issue 1766 until the receiving issue's text names them: C-0687 (several safe-write helpers and two backup namers) and C-1242 (helpers duplicated and shared through private names) go to issue 1773; C-1240 (a dead fallback to the stale plugin copy) and C-1383 (the same fallback, unreachable in a checkout) go to issue 1786. This work already brings the package's two backup namers down to one.
- `ccsession-tag/install.sh`, a separate script that also rewrites `settings.json` with one fixed backup name (`:159-167`), is not covered. `superclaude install` does not use it. It has a similar fault and deserves its own issue.
- Not checked: no test, lint or installer was run while this work was specified, and none of the commands above were run.
- Not checked: what `touch(exist_ok=False)` from Python's standard library does on a dangling link. The backup rule above relies on it failing; this was not run.

## Revision 1

- Replaces package: TASK-WF-plan02SafeSettin-20261225-140426 (archived under .dev/tasks/archive/TASK-WF-plan02SafeSettin-20261225-140426/)
- Review report: .dev/tasks/archive/TASK-WF-plan02SafeSettin-20261225-140426/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-plan02SafeSettin-20261225-150542 (archived under .dev/tasks/archive/TASK-WF-plan02SafeSettin-20261225-150542/)
- Review report: .dev/tasks/archive/TASK-WF-plan02SafeSettin-20261225-150542/artifacts/reflect-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
