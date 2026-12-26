review: final, outside the 4-review cap

# Final review: plan TASK-WF-plan03PinnedPlug-20261225-195735 after the Medium pass

No blocking finding. The changed lines have one Medium weakness and one wording note.

## Evidence

This is the coordinator's `diff -w` output, with long lines cut to the changed part.

**BEFORE (baseline)**
```
6   slug: TASK-WF-plan03PinnedPlug-20261225-195407
23  - Never run the installer [...] Every test and every by-hand run uses a temporary home and passes it explicitly.
34  - For whoever opens the pull request: [...] and may miss an entry that has `url` instead of `repo`.
167 Then save the evidence for closing the issue:
170 - a by-hand run in `./artifacts/t6-by-hand.log`: in a folder made with `mktemp -d`, a settings file that holds only [...]; one `uv run python` command calls `apply_settings_defaults` with that folder as the home; [...]
```

**AFTER (candidate)**
```
6   slug: TASK-WF-plan03PinnedPlug-20261225-195735
23  [...] passes it explicitly. Each pytest command a task of this plan names, and the Task 6 by-hand command, is started as `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest ...` (`python ...` by hand), [...] the criteria below leave this prefix out. The executor's full run before the commit is not changed by this.
34  [...] instead of `repo`. Under the same heading, also say that the by-hand result covers the settings merge only and is not check 4, and that sub-issue 1801 is not ready to close until check 4 has passed [...] Name the sub-issue only with a `Refs` line. Ask the coordinator who runs check 4. Also say there that whoever runs check 4 records the `gitCommitSha` [...] runs `superclaude install` a second time [...] Say that `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` [...] and `docs/designs/issue-watcher.md` (lines 106 and 640) still say [...] Name `tests/cli/test_install_skill_safety.py` and `tests/cli/test_settings_write_safety.py` as the earlier safety tests that were run again.
167 Then save this build's evidence (closing the sub-issue also needs acceptance check 4, see Constraints):
170 - a by-hand run [...] a file `.claude/settings.json` in that folder that holds only [...]; one command, started as the Constraints section says with `HOME` set to that folder, calls `apply_settings_defaults` with that folder as the home; [...]
```

## Findings

### F1. Medium (origin=changed, plan line 23): the full test run is left outside the temporary-home rule

- **What the two texts say:** line 83 of the source says "Every run and every test uses a temporary HOME" and that other folder overrides are set before the code is loaded. The new last sentence of plan line 23 says the executor's full run before the commit is not changed by the new command prefix. That run includes the two earlier safety test files (plan line 31).
- **Effect:** unless the executor's own test step isolates the home folder, the full run keeps the real `HOME` and any folder overrides already set. I found no suite-wide `HOME` isolation in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/conftest.py`.
- **Why it does not block:** plan line 23 still requires every test to pass a temporary home explicitly. I found no test that writes to the real home, though I did not search the whole suite for one. The baseline plan treated the full run the same way.

### F2. Note (origin=changed, plan line 34): "only with a `Refs` line"

The same paragraph also asks for a sentence that names sub-issue 1801 in ordinary text. The evident meaning is "link it with `Refs`, never with a closing keyword", and the required sentence as written would not close the issue.

## Follow-up candidates

- **F1:** either run the full suite with the same prefix, or say why it is exempt. Check that the suite passes that way first, because only the three affected files have been tried.
- **F2:** reword to "Link the sub-issue only with a `Refs` line, never with a closing keyword."

## What I covered

- **Command prefix:** the form is valid: `env` takes the `-u` options, then the `HOME=` assignment, then the program. I rely on the coordinator's report of 268 passing tests on the unchanged code. I ran nothing.
- **By-hand run (Task 6):** `apply_settings_defaults` reads `<home>/.claude/settings.json` (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/install_user_setup.py`, lines 251 and 266-272). An old key set to `false` carries over to the new key once Task 3 adds the map entry, so the criterion on plan line 176 can be met.
- **Check 4 instructions:**
  - They are consistent with source line 66 and with the ban on running the installer on this machine, because they apply to a different workspace.
  - `superclaude install` reaches the plugin step (`/home/coder/workspaces/worktrees/IronClaude/issue-1766/src/superclaude/cli/main.py`, line 249).
  - "already installed" is a message the code really returns.
- **Documents named as out of date:** lines 106 and 640 of `/home/coder/workspaces/worktrees/IronClaude/issue-1766/docs/designs/issue-watcher.md` say the check raises. Open question C3 in `/home/coder/workspaces/worktrees/IronClaude/issue-1766/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (line 2075) asks for the change Task 6 makes.
- **Safety test files:** both named files exist under `/home/coder/workspaces/worktrees/IronClaude/issue-1766/tests/cli/`.
- **Not checked:** I did not re-review unchanged parts of the plan or re-grade M1 to M6.

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "missing-requirement", "anchor": "The executor's full run before the commit is not changed by this.", "refs": [], "claim": "Medium: the source requires a temporary HOME for every run and test, but the changed sentence leaves the executor's full run, including the two safety test files, outside the new command prefix."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Name the sub-issue only with a `Refs` line.", "refs": [], "claim": "Note: the same paragraph also asks for a plain-text sentence naming sub-issue 1801, so the wording should say to link it only with Refs and never with a closing keyword."}
```
