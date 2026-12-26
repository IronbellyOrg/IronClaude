model_observed: claude-sonnet-5-6
Thirteen findings. None is HIGH: from reading the code, the agreed changes leave no named check unpassable. Three are MEDIUM and unaddressed (INV-003, INV-004, INV-007).

Short names used below, all under `/home/coder/workspaces/worktrees/IronClaude/issue-1766/`:
- **plan** and **source**: `TASK-WF-plan03PinnedPlug-20261225-190230.md` and `source.md` in `.dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/`
- **tests**: `tests/cli/test_install_user_setup.py`
- **installer**: `src/superclaude/cli/install_user_setup.py`

ID: INV-001
CATEGORY: state_variables
ASSUMPTION: After the first fix (switch off the new plugin too), the old-opt-out test's remaining assertions stay true in the home it reuses.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: tests:287,306-323 with installer:444,474-478: no pinned plugin stays on, so no catalogue folder is written, official plugins are still installed (so `calls` is not empty) and no Ponytail command appears.

ID: INV-002
CATEGORY: state_variables
ASSUMPTION: The "everything installed" state the plan describes for the second run of the new both-copies test is enough for no command to be recorded.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan:71 does not list the official marketplace as registered; if the test switches on any official plugin, installer:501-509 records a marketplace add, so it passes as described only when the two Understand-Anything ids are the only ones on.

ID: INV-003
CATEGORY: guard_conditions
ASSUMPTION: Whoever runs the fresh-install check on a throwaway workspace will be running this branch's installer.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: plan:34 and source:66 name no build or commit, and the agreed wording only says `superclaude install`; a build without this change still ships the unpinned id (`src/superclaude/cli/user_settings_defaults.json:41`), so the recorded commit would tell nothing.

ID: INV-004
CATEGORY: guard_conditions
ASSUMPTION: "Check 4 has been run and posted" is a sufficient condition for closing sub-issue 1801.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: the closing condition never says "passed"; if Claude Code records another commit or none for a subfolder plugin, installer:462-469,515-518 runs an update on every install, and the wording lets the sub-issue close with that failure posted.

ID: INV-005
CATEGORY: guard_conditions
ASSUMPTION: When the notice says the old copy is "beside the pinned copy", the pinned copy is actually installed.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan:115,120 prints it on the failure return too (installer:497-499,553-557); a user with a refused or failed pinned install who follows it is left with no copy until a later install succeeds, although source:39 asks for the sentence whenever both ids are on.

ID: INV-006
CATEGORY: guard_conditions
ASSUMPTION: The temporary-home command does not break uv, the bare-Python guard hook, the shared test setup, or the tests in this file that pass no home.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: `HOME` changes only after `uv run`; `/home/coder/.claude/hooks/block-bare-python.sh:131-134` sees `uv` as the command word; `tests/conftest.py` reads no home; tests:626-660 replaces all six setup steps.

ID: INV-007
CATEGORY: interaction_effects
ASSUMPTION: A rule added on plan line 23 (temporary home for every pytest run) will be followed although the acceptance commands stay as written.
STATUS: UNADDRESSED
SEVERITY: MEDIUM
EVIDENCE: plan:78,105,126,145,172,173 still give plain `uv run pytest ...`; the second fix rewrites line 105 in that plain form, so whoever runs or checks a task gets two conflicting instructions.

ID: INV-008
CATEGORY: interaction_effects
ASSUMPTION: The full test run before the commit still passes if it also starts with an empty temporary home.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan:31 has that run, and "every pytest run of this work" covers it; `.github/` sets no global git identity, which suggests tests do not need one, but nobody has run the suite with an empty home.

ID: INV-009
CATEGORY: count_divergence
ASSUMPTION: The "existing user" test still models an existing user after a third pinned plugin is added.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: tests:183-186 lists only Ponytail and TypeSafe as pinned, so the new pinned id is pre-seeded as if old users already had it; the test still passes, but no longer shows the new key being added for them, and Task 3 does not list it.

ID: INV-010
CATEGORY: count_divergence
ASSUMPTION: No other test or count breaks from the third catalogue entry, the removed marketplace or the renamed key.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: only tests:323,693,697 become false; tests:793 edits catalogue entry 0, which stays Ponytail because the new entry goes last; 10 + 3 + 5 + 9 + 1 = 28 entries, against 29 and 2 marketplaces today at `docs/getting-started/installation.md:625`.

ID: INV-011
CATEGORY: collection_boundaries
ASSUMPTION: The corrected test filter selects nothing that must still fail after Task 3, apart from the one allowed test.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: of the six new tests, the defaults, opt-out and move-to-pin ones are selected and can pass; both-copies is selected (via "unpinned") and allowed to fail; the Orca one is not selected; the browser one is excluded.

ID: INV-012
CATEGORY: sufficiency_challenge
ASSUMPTION: The first two fixes, with the plan's own edits, are enough for the Task 3 filter run and the Task 6 full-file run.
STATUS: ADDRESSED
SEVERITY: LOW
EVIDENCE: it would be false if the new catalogue entry went first (tests:793) or Task 2's tests were set up as in INV-002; I traced the selected settings and plugin tests (tests:85-434, 627-660, 670-1111) and found no other failing gate, and tests:1215 and the Orca test are fixed by Tasks 5 and 6.

ID: INV-013
CATEGORY: state_variables
ASSUMPTION: The by-hand run's settings file is where the settings step reads it.
STATUS: UNADDRESSED
SEVERITY: LOW
EVIDENCE: plan:169 says "a settings file" in the temporary folder, but installer:251 reads `<folder>/.claude/settings.json`; put at the folder root, the new key is added as `true` and plan:175 fails.

**Checked with no finding**

The test filter also matches file and folder names and parameter labels; none of them pulls in an extra failing test. In the two-implementation Orca comparison, nine odd replies give no result in both versions and only the mixed list differs, as plan:163 says. The test that expects an unscripted program to raise (`tests/issue_watch/test_find_orca_parity.py:281-283`) still does, because the new catch does not cover that error. The two Orca adapter tests (`tests/observe/test_adapter.py:85-134`) feed well-formed replies. I ran nothing, so every pass or fail prediction comes from reading the code.
