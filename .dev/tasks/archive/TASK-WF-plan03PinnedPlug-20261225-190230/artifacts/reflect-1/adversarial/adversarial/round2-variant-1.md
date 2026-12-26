model_observed: claude-sonnet-5-6
## Response to criticisms

The plan is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md`. "Source" is `source.md` beside it.

1. **"The fresh-install check is graded non-blocking, although disclosing it does not perform it."** True that disclosure performs nothing. I still hold "not blocking", for the reasons below. This reverses my Round 1 concession.
2. **"Misses the isolation rule."** Conceded.
3. **"The filter fix without parentheses does not work."** Conceded.
4. **"Labels conflict."** Conceded for the two rows marked both Medium and LOW. The "Regression" label is explained on card line 27 ("0 as spec units"), though it is still confusing.

## C-002 decision (isolation before the code is loaded)

**Medium.** No planned test or run would behave differently.

- The settings merge (installer lines 243-307), which is all the by-hand run calls, reads no environment variable.
- The plugin step reads the environment at line 533 only to hand it to the program call the tests replace.
- The browser test's setup already clears both folder overrides (test lines 1122-1123).
- The Orca test replaces the program call.
- The installer file reads no home folder when it is loaded.

Correcting plan lines 23, 63 and 169 therefore changes no acceptance check, quoted value or product behaviour. The rule is not absent in substance, because no planned run can reach the real home folder. It is not a Safety matter either. It is still a real defect: the plan drops the second half of a source safety rule, so a forgotten replacement would have no backstop.

A setup step inside the test file cannot fix it. The file loads the installer before any such step runs, and plan line 79 forbids other line changes. The fix has to be on the command line.

## X-001 and C-001 decision (the fresh-install check)

**Strongest case for blocking:** source line 66 names the check, and source line 90 needs "the result of the by-hand check" to close. Plan line 34 pastes a settings merge as "the by-hand result", which can be read as meeting that. It is the only check that shows Claude Code accepts the new entry. Also, the ban covers this machine only, and check 4 is meant to run elsewhere.

**Strongest case for Medium:** the check is named in the plan, with its reason, and recorded as not run on the instruction of the person who approves plans. "Until then" expects a later run. No build task here could run it.

**Mine: Medium.** The step is deferred and visible, not silently absent. What is missing is someone to run it and a rule that the sub-issue stays open. It would be blocking if the pull request closed 1801 on merge; the plan says nothing either way, so the fix must.

The "already installed" question stays Medium.

## Updated assessment of Variant 2

- It is right on the broken test and the filter, and it alone found the isolation gap.
- It grades isolation too high, and "Missing" overstates a rule that the planned runs satisfy in effect.
- Counting the notice test is wrong, because plan line 105 already allows that failure.
- It offers no fixes.
- Its FAIL verdict stands on the two real blockers.

## Agreed fixes

1. **Task 3, under "update what this change makes untrue", add:**
   > `:307-311`, in `test_settings_defaults_carry_old_ponytail_opt_out`: also set `off["enabledPlugins"]["understand-anything@ironclaude"] = False`, and change the comment to say that every other catalogue plugin is switched off too.

   In line 105, change `:282-303` to `:282-323`.

2. **Line 105, replace the filter with:**
   > `-k "(defaults or opt_out or pin or plugins or skill_creator) and not playwright"`

3. **Line 34, after item (a), add:**
   > The by-hand result is a run of the settings merge only and is not acceptance check 4. Sub-issue 1801 stays open until check 4 has been run on a throwaway workspace that is not this machine and its result is posted on the sub-issue; the pull request uses no closing word (such as "Closes") for 1801. Whoever opens the pull request asks the coordinator to name who runs it.

4. **Line 34, after fix 3, add:**
   > That person also runs `superclaude install` a second time and records whether the plugin step says "already installed", because nobody has checked which commit Claude Code records for a `git-subdir` plugin.

5. **Line 23, after the last sentence, add:**
   > Each test command and by-hand command this plan names is also started with a temporary `HOME` and the other folder overrides cleared, so that this holds before the code is loaded: `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" <pytest or python command>`.

   **Line 169**, after "one `uv run python` command", add:
   > , started as the Constraints section says, with `HOME` set to the same temporary folder,

   Putting `env` after `uv run` leaves `uv`'s own cache where it is.

6. **Line 34, add (do not edit the documents; lines 19 and 199 exclude them):**
   > Say that `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (lines 1852, 2034, 2048 and 2075) and `docs/designs/issue-watcher.md` (lines 106 and 640) still describe the Orca check as raising on odd output, that this work does not change them, and that it answers the open owner question C3 in the first file.

7. **Line 34, add:**
   > Name `tests/cli/test_install_skill_safety.py` and `tests/cli/test_settings_write_safety.py` as the earlier safety tests run again in the regression gate.

## Per-point final positions

- **S-001:** Variant 2 (states FAIL); Note.
- **S-002:** Variant 1 (gives fixes); Note.
- **C-001:** QUALIFY, gap real; Medium.
- **C-002:** QUALIFY, gap real; Medium.
- **C-003:** QUALIFY, both methods found things; not a finding.
- **X-001:** Variant 1, not blocking.
- **X-002:** Variant 1; Blocking (Decision).
- **A-001:** ACCEPT; Blocking (Decision).

## New evidence

- **Stale documents:** the reference file is out of date in more places than either card listed (fix 6).
- **Other tests:** in the parts of the test file I read (lines 118-245, 282-323, 668-1082), only the opt-out test breaks because of the new plugin.
- **Note:** plan line 121 narrows source line 39 ("whenever both ids are on"): no notice appears when the `claude` program is missing. The plan states its reason.

Not checked: I ran nothing, including whether the test file still passes with a temporary `HOME`. All predicted failures come from reading the code.
