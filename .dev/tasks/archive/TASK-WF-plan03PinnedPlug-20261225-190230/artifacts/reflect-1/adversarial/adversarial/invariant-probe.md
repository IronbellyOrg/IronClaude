# Invariant Probe Results

## Round 2.5: Fault-Finder Analysis

| ID | Category | Assumption | Status | Severity | Evidence |
|----|----------|------------|--------|----------|----------|
| INV-001 | state_variables | After the first fix (switch off the new plugin too), the old-opt-out test's remaining assertions stay true in the home it reuses. | ADDRESSED | LOW | tests:287,306-323 with installer:444,474-478: no pinned plugin stays on, so no catalogue folder is written, official plugins are still installed (so `calls` is not empty) and no Ponytail command appears. |
| INV-002 | state_variables | The "everything installed" state the plan describes for the second run of the new both-copies test is enough for no command to be recorded. | UNADDRESSED | LOW | plan:71 does not list the official marketplace as registered; if the test switches on any official plugin, installer:501-509 records a marketplace add, so it passes as described only when the two Understand-Anything ids are the only ones on. |
| INV-003 | guard_conditions | Whoever runs the fresh-install check on a throwaway workspace will be running this branch's installer. | UNADDRESSED | MEDIUM | plan:34 and source:66 name no build or commit, and the agreed wording only says `superclaude install`; a build without this change still ships the unpinned id (`src/superclaude/cli/user_settings_defaults.json:41`), so the recorded commit would tell nothing. |
| INV-004 | guard_conditions | "Check 4 has been run and posted" is a sufficient condition for closing sub-issue 1801. | UNADDRESSED | MEDIUM | the closing condition never says "passed"; if Claude Code records another commit or none for a subfolder plugin, installer:462-469,515-518 runs an update on every install, and the wording lets the sub-issue close with that failure posted. |
| INV-005 | guard_conditions | When the notice says the old copy is "beside the pinned copy", the pinned copy is actually installed. | UNADDRESSED | LOW | plan:115,120 prints it on the failure return too (installer:497-499,553-557); a user with a refused or failed pinned install who follows it is left with no copy until a later install succeeds, although source:39 asks for the sentence whenever both ids are on. |
| INV-006 | guard_conditions | The temporary-home command does not break uv, the bare-Python guard hook, the shared test setup, or the tests in this file that pass no home. | ADDRESSED | LOW | `HOME` changes only after `uv run`; `/home/coder/.claude/hooks/block-bare-python.sh:131-134` sees `uv` as the command word; `tests/conftest.py` reads no home; tests:626-660 replaces all six setup steps. |
| INV-007 | interaction_effects | A rule added on plan line 23 (temporary home for every pytest run) will be followed although the acceptance commands stay as written. | UNADDRESSED | MEDIUM | plan:78,105,126,145,172,173 still give plain `uv run pytest ...`; the second fix rewrites line 105 in that plain form, so whoever runs or checks a task gets two conflicting instructions. |
| INV-008 | interaction_effects | The full test run before the commit still passes if it also starts with an empty temporary home. | UNADDRESSED | LOW | plan:31 has that run, and "every pytest run of this work" covers it; `.github/` sets no global git identity, which suggests tests do not need one, but nobody has run the suite with an empty home. |
| INV-009 | count_divergence | The "existing user" test still models an existing user after a third pinned plugin is added. | UNADDRESSED | LOW | tests:183-186 lists only Ponytail and TypeSafe as pinned, so the new pinned id is pre-seeded as if old users already had it; the test still passes, but no longer shows the new key being added for them, and Task 3 does not list it. |
| INV-010 | count_divergence | No other test or count breaks from the third catalogue entry, the removed marketplace or the renamed key. | ADDRESSED | LOW | only tests:323,693,697 become false; tests:793 edits catalogue entry 0, which stays Ponytail because the new entry goes last; 10 + 3 + 5 + 9 + 1 = 28 entries, against 29 and 2 marketplaces today at `docs/getting-started/installation.md:625`. |
| INV-011 | collection_boundaries | The corrected test filter selects nothing that must still fail after Task 3, apart from the one allowed test. | ADDRESSED | LOW | of the six new tests, the defaults, opt-out and move-to-pin ones are selected and can pass; both-copies is selected (via "unpinned") and allowed to fail; the Orca one is not selected; the browser one is excluded. |
| INV-012 | sufficiency_challenge | The first two fixes, with the plan's own edits, are enough for the Task 3 filter run and the Task 6 full-file run. | ADDRESSED | LOW | it would be false if the new catalogue entry went first (tests:793) or Task 2's tests were set up as in INV-002; I traced the selected settings and plugin tests (tests:85-434, 627-660, 670-1111) and found no other failing gate, and tests:1215 and the Orca test are fixed by Tasks 5 and 6. |
| INV-013 | state_variables | The by-hand run's settings file is where the settings step reads it. | UNADDRESSED | LOW | plan:169 says "a settings file" in the temporary folder, but installer:251 reads `<folder>/.claude/settings.json`; put at the folder root, the new key is added as `true` and plan:175 fails. |

## Summary

- **Total findings**: 13
- **ADDRESSED**: 5
- **UNADDRESSED**: 8
  - HIGH: 0
  - MEDIUM: 3
  - LOW: 5

The fault-finder's full text, including what it checked with no finding, is in invariant-probe-raw.md.
