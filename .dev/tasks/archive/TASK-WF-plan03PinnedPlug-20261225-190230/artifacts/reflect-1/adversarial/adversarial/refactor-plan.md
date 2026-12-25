# Refactoring Plan: merged verdict for the plan review of sub-issue 1801

## Overview

- Base variant: reviewer-1-card (persona analyzer), `variant-1-original.md`
- Incorporated variant: reviewer-2-card (persona qa), `variant-2-original.md`
- Planned changes: 9. Rejected: 3. Overall risk: Low (the output is a merged list of findings; nothing is executed)
- Output: `../merged-verdict.yaml` (one level above this folder), in the shape of the merged verdict of the previous run: `.dev/tasks/archive/TASK-WF-plan02SafeSettin-20261225-140426/artifacts/reflect-1/adversarial/merged-verdict.yaml`
- "Plan" below means `.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md`; "source" means `source.md` beside it; "tests" means `tests/cli/test_install_user_setup.py`; "installer" means `src/superclaude/cli/install_user_setup.py`.

## Planned Changes

### Change 1: keep base F1 (the broken opt-out test) as blocking, merged with reviewer-2-card F3

- Source: base F1; reviewer-2-card F3 is the same defect (counted once, `merged_with`).
- Grade after the debate: Blocking (Decision): the Task 3 acceptance run and source acceptance check 3 cannot pass. `blocking_flag_correct: true`.
- Rationale: A-001 accepted by all four advocate statements (95%); the filter selects the test (run output O1); INV-001 and INV-012 show the fix is enough and leaves the test's other assertions true.
- recommended_fix: In Task 3, in the list under "update what this change makes untrue", add: "`:304-323`, in `test_settings_defaults_carry_old_ponytail_opt_out`: the test also sets `off["enabledPlugins"]["understand-anything@ironclaude"] = False` beside the TypeSafe line (`:310`), and the comment at `:307` says that every catalogue plugin is switched off." In the third acceptance criterion of Task 3, cite the Ponytail and TypeSafe tests at `:122-176` and `:282-323` instead of `:282-303`.
- Risk: Low.

### Change 2: keep base F2 (the test filter) as blocking, merged with reviewer-2-card F2

- Source: base F2; reviewer-2-card F2 is the same defect. The part of reviewer-2-card F2 about the notice test is dropped: plan line 105 already allows that test to fail (X-002, 95%).
- Grade after the debate: Blocking (Decision): the Task 3 acceptance check cannot pass. `blocking_flag_correct: true`.
- Rationale: both Round 1 advocates and the calibrator: in a `-k` expression `and` binds tighter than `or`, so the existing terms need parentheses; INV-011 enumerates the six new tests against the corrected filter.
- recommended_fix: In the third acceptance criterion of Task 3 replace the filter by `-k "(defaults or opt_out or pin or plugins or skill_creator) and not playwright"`.
- Risk: Low.

### Change 3: keep base F3 (the fresh-install check) as Medium, merged with reviewer-2-card F1, with INV-003 and INV-004 folded into the fix

- Source: base F3 (MAJOR, blocking false); reviewer-2-card F1 (blocking true) is the same defect; its blocking flag is withdrawn (`blocking_flag_correct: false` for that card's flag; X-001, 85%).
- Grade after the debate: Medium. Both Round 2 advocates: the check is named, disclosed as not run on the approver's instruction, cannot be run by this work, and merging cannot close the sub-issue. What is missing is a runner, the build to run, and a closing condition that requires a pass.
- recommended_fix: Append to the Constraints line for whoever opens the pull request: "Under the same heading, also say that the by-hand result is a run of the settings merge only and is not acceptance check 4, and that sub-issue 1801 is not ready to close until check 4 has been run with a build of this branch (or of a branch that contains this change) on a throwaway workspace other than this machine, has passed, and its result is posted on the sub-issue. Name the sub-issue only with a `Refs` line. Ask the coordinator who runs check 4." In Task 6 replace "Then save the evidence for closing the issue:" with "Then save this build's evidence (closing the sub-issue also needs acceptance check 4, see Constraints):".
- Risk: Low.

### Change 4: keep base F4 (the recorded commit) as Medium

- Source: base F4 (MINOR, blocking false). Grade after the debate: Medium (a real unknown that decides whether every later install updates over the network; nothing named in this plan rests on it).
- recommended_fix: Append to the same Constraints line: "Whoever runs check 4 also records the `gitCommitSha` held for `understand-anything@ironclaude` in that workspace's `~/.claude/plugins/installed_plugins.json`, runs `superclaude install` a second time and records the plugin step's whole message. Expected: the pinned commit and "already installed"; anything else is reported on the sub-issue before it is closed."
- Risk: Low.

### Change 5: incorporate reviewer-2-card F4 (the isolation rule) as Medium, with INV-007 and INV-008 folded into the fix

- Source: reviewer-2-card F4 (blocking true); the blocking flag is withdrawn by its own Round 2 advocate (`blocking_flag_correct: false`; C-002, 90%).
- Grade after the debate: Medium: the plan drops the second half of source line 83, but no planned test or run behaves differently (installer lines 243-307, 533, 563-566, 599; tests lines 1122-1123).
- recommended_fix: Append to the Constraints line that bans runs against the real home: "Each pytest command a task of this plan names, and the Task 6 by-hand command, is started with a temporary home and no folder overrides, so that this holds before the code is loaded: `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest ...` (`python ...` for the by-hand command). The acceptance criteria below write these commands without that prefix for short. The executor's full run before the commit is not changed by this line." In Task 6, in the by-hand run, replace "one `uv run python` command calls" with "one command, started as the Constraints section says with `HOME` set to that folder, calls".
- Risk: Low.

### Change 6: keep base F5 (two stale documents) as Medium

- Source: base F5 (MINOR, blocking false). Grade after the debate: Medium; the Round 2 advocates found more lines of the reference document that say the same, so the fix names the documents and does not edit them (plan lines 19 and 199 keep documentation edits to `docs/getting-started/installation.md`).
- recommended_fix: Append to the Constraints line for whoever opens the pull request: "Say that `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` (in several sections, including its open question C3) and `docs/designs/issue-watcher.md` (lines 106 and 640) still say the installer's Orca check raises on some odd replies, that this work does not change them, and that it makes the change question C3 asks about."
- Risk: Low.

### Change 7: add extra point E2 (the safety tests are not named in the pull request text) as Medium

- Source: the blind calibration of the first-pass card; both Round 1 advocates grade it Medium.
- recommended_fix: Append to the same Constraints line: "Name `tests/cli/test_install_skill_safety.py` and `tests/cli/test_settings_write_safety.py` as the earlier safety tests that were run again."
- Risk: Low.

### Change 8: add INV-013 (where the by-hand settings file goes) as Medium

- Source: the fault-finder. The by-hand run says "a settings file" in the temporary folder; the settings step reads `<folder>/.claude/settings.json` (installer line 251). A file at the folder root is not read, the new key is added as `true`, and the Task 6 criterion on `t6-by-hand.log` fails.
- recommended_fix: In Task 6, in the by-hand run, replace "a settings file that holds only" with "a file `.claude/settings.json` in that folder that holds only".
- Risk: Low.

### Change 9: incorporate reviewer-2-card F5 and three probe items as Notes

- reviewer-2-card F5 (the review's own requirement table omits three ordering rules): Note; it is a review input, and plan line 30 states the two later-work rules.
- INV-002 (the "everything installed" state of the both-copies test must also register the official marketplace, or keep only the two Understand-Anything ids on): Note.
- INV-005 (the notice is also printed on the failure return, when the pinned copy may not be installed; source line 39 asks for it whenever both ids are on): Note.
- INV-009 (the existing-user test at tests lines 183-186 pre-seeds the new pinned id only if Task 3 adds it there; the test passes either way): Note.

## Changes NOT Being Made

- reviewer-2-card F1 as blocking (X-001): rejected; both Round 2 advocates grade it Medium once the instructed deferral and the Refs-only rule are known.
- reviewer-2-card F4 as blocking (C-002): rejected; no planned test or run behaves differently.
- The unparenthesised filter fix of the base card ("add `and not playwright`"): rejected; it leaves `pin` selecting the browser test.

## Risk Summary

Every change edits the merged list of findings only. Rollback: the two cards and the transcript stay on disk.

## Review Status

Auto-approved (non-interactive), 2026-12-25.
